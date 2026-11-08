"""Backends that Edu-app programs run against: a real robot or a simulator."""

from __future__ import annotations

import asyncio
import inspect
import math
import time
from dataclasses import dataclass, field
from typing import Any, Callable


async def _call_handler(handler: Callable[..., Any], args: tuple) -> None:
    n = len(inspect.signature(handler).parameters)
    result = handler(*args[:n])
    if inspect.isawaitable(result):
        await result


class RobotHalted(Exception):
    """The host stopped the program for safety (see :meth:`RobotBackend.halt`)."""


class RobotBackend:
    """Drives a real robot through spherov2's ``SpheroEduAPI``.

    ``api`` must already be entered (``with SpheroEduAPI(toy) as api``).
    ``max_speed`` caps every speed the program asks for (0-255).

    Each command waits for the robot's reply, about 0.1 s on a BOLT+ over
    BLE (measured Oct 2026), and blocks the program meanwhile. So
    ``set_heading``/``set_speed`` calls that wouldn't change what the robot
    is doing aren't sent.
    """

    def __init__(self, api: Any, max_speed: int = 255):
        self.api = api
        self.max_speed = max_speed
        self._loop: asyncio.AbstractEventLoop | None = None
        self._heading: int | None = None
        self._speed: int | None = None
        self.halted: str | None = None

    def halt(self, reason: str) -> None:
        """Stop the robot and refuse to drive it again; the program ends at its next wait.

        Safe to call from another thread.
        """
        if self.halted is None:
            self.halted = reason
            self.api.stop_roll()

    def display_command(self, command: int, data: list[int] | None = None) -> None:
        """Send a BOLT+ LCD command; other robots have no LCD, so do nothing."""
        toy = getattr(self.api, "_SpheroEduAPI__toy", None)
        if hasattr(toy, "display_command"):
            toy.display_command(command, data)

    def __getattr__(self, name: str) -> Any:
        if name in ("roll", "spin"):  # these change heading and speed themselves
            self._heading = self._speed = None
        return getattr(self.api, name)

    def _cap(self, speed: int) -> int:
        return max(-self.max_speed, min(self.max_speed, speed))

    def set_speed(self, speed: int) -> None:
        if self.halted:
            return
        speed = self._cap(speed)
        if speed != self._speed or self._heading is None:
            self.api.set_speed(speed)
            self._speed = speed

    def set_heading(self, heading: int) -> None:
        if self.halted:
            return
        if heading != self._heading or self._speed is None:
            self.api.set_heading(heading)
            self._heading = heading

    def stop_roll(self, heading: int | None = None) -> None:
        self.api.stop_roll(heading)
        self._speed = 0
        if heading is not None:
            self._heading = heading

    @staticmethod
    def color(r: int, g: int, b: int) -> Any:
        from spherov2.types import Color

        return Color(r, g, b)

    @staticmethod
    def now() -> float:
        return time.monotonic()

    async def sleep(self, seconds: float) -> None:
        await asyncio.sleep(seconds)
        if self.halted:
            raise RobotHalted(self.halted)

    async def raw_motor(self, left: int, right: int, duration: float) -> None:
        if self.halted:
            raise RobotHalted(self.halted)
        await asyncio.to_thread(self.api.raw_motor, self._cap(left), self._cap(right), duration)

    def register_event(self, name: str, handler: Callable[..., Any]) -> None:
        from spherov2.sphero_edu import EventType

        loop = asyncio.get_running_loop()

        # spherov2 calls listeners on a new thread as listener(api, *args).
        def listener(_api: Any, *args: Any) -> None:
            asyncio.run_coroutine_threadsafe(_call_handler(handler, args), loop)

        self.api.register_event(EventType[name], listener)

    async def run_for(self, coro: Any, seconds: float) -> None:
        try:
            await asyncio.wait_for(coro, seconds)
        except asyncio.TimeoutError:
            pass


class _TimeUp(Exception):
    pass


@dataclass
class SimBackend:
    """A rough 2D simulator with a virtual clock.

    It's for checking program logic without a robot, not for predicting real
    behaviour. Assumptions (not measured): ground speed is
    ``cm_per_unit * speed`` and approaches it with time constant ``tau``;
    the robot points exactly where it's told, instantly (or approaching it
    with time constant ``turn_lag``, at most ``max_turn_rate`` degrees per
    second, if set); no slipping.

    ``delay`` advances virtual time, so a 60 s program runs in well under a
    second. ``delay_overhead`` adds extra time to every wait, to mimic a host
    (like the Edu app) whose loop runs slower than the delays it's asked for.
    ``command_latency`` is the time each command to the robot takes (a BOLT+
    over BLE: about 0.1 s); like ``RobotBackend``, unchanged
    ``set_heading``/``set_speed`` calls are free.
    Below ``min_moving_speed`` the robot only creeps (30% of the usual ground
    speed), like a BOLT+ on hardwood at speeds under about 35.
    ``max_speed`` caps commanded speed, like ``RobotBackend``'s cap.
    ``trace`` holds ``(t, x, y, heading, speed_cm_s)`` samples.
    """

    cm_per_unit: float = 0.7
    tau: float = 0.25
    dt: float = 0.01
    sample_every: float = 0.05
    delay_overhead: float = 0.0
    max_turn_rate: float | None = None
    turn_lag: float = 0.0
    command_latency: float = 0.0
    min_moving_speed: int = 0
    max_speed: int = 255
    log: Callable[[str], None] | None = None

    t: float = 0.0
    x: float = 0.0
    y: float = 0.0
    v: float = 0.0
    distance: float = 0.0
    heading: int = 0
    speed: int = 0
    actual_heading: float = 0.0
    trace: list[tuple[float, float, float, int, float]] = field(default_factory=list)
    _limit: float | None = None
    _next_sample: float = 0.0

    # --- clock ---------------------------------------------------------
    def now(self) -> float:
        return self.t

    async def sleep(self, seconds: float) -> None:
        end = self.t + max(0.0, seconds) + self.delay_overhead
        if self._limit is not None:
            end = min(end, self._limit)
        while self.t < end - 1e-9:
            self._step(min(self.dt, end - self.t))
        await asyncio.sleep(0)
        if self._limit is not None and self.t >= self._limit - 1e-9:
            raise _TimeUp

    async def run_for(self, coro: Any, seconds: float) -> None:
        self._limit = self.t + seconds
        try:
            await coro
        except _TimeUp:
            pass
        finally:
            self._limit = None

    def _step(self, dt: float) -> None:
        target = self.cm_per_unit * self.speed
        if abs(self.speed) < self.min_moving_speed:
            target *= 0.3
        self.v += (target - self.v) * min(1.0, dt / self.tau)
        diff = (self.heading - self.actual_heading + 180) % 360 - 180
        turn = diff if self.turn_lag <= 0 else diff * min(1.0, dt / self.turn_lag)
        if self.max_turn_rate is not None:
            limit = self.max_turn_rate * dt
            turn = max(-limit, min(limit, turn))
        self.actual_heading = (self.actual_heading + turn) % 360
        h = math.radians(self.actual_heading)
        self.x += self.v * math.sin(h) * dt
        self.y += self.v * math.cos(h) * dt
        self.distance += abs(self.v) * dt
        self.t += dt
        if self.t >= self._next_sample:
            self.trace.append((round(self.t, 3), self.x, self.y, round(self.actual_heading),
                               self.v))
            self._next_sample += self.sample_every

    def _spend(self) -> None:
        """Advance the clock by one command's round trip (capped at the run's limit)."""
        end = self.t + self.command_latency
        if self._limit is not None:
            end = min(end, self._limit)
        while self.t < end - 1e-9:
            self._step(min(self.dt, end - self.t))

    def _say(self, msg: str) -> None:
        if self.log:
            self.log(f"[{self.t:7.2f}s] {msg}")

    # --- commands --------------------------------------------------------
    @staticmethod
    def color(r: int, g: int, b: int) -> tuple[int, int, int]:
        return (r, g, b)

    def set_speed(self, speed: int) -> None:
        speed = max(-self.max_speed, min(self.max_speed, speed))
        if speed != self.speed:
            self._spend()
        self.speed = speed
        self._say(f"set_speed({self.speed})")

    def set_heading(self, heading: int) -> None:
        if heading % 360 != self.heading:
            self._spend()
        self.heading = heading % 360

    def stop_roll(self, heading: int | None = None) -> None:
        self._spend()
        if heading is not None:
            self.heading = heading % 360
        self.speed = 0
        self._say("stop_roll()")

    async def raw_motor(self, left: int, right: int, duration: float) -> None:
        # Approximation: average power as speed, no turning.
        self.speed = max(-self.max_speed, min(self.max_speed, (left + right) // 2))
        await self.sleep(duration)
        self.speed = 0

    def register_event(self, name: str, handler: Callable[..., Any]) -> None:
        self._say(f"register_event({name}) (events aren't simulated)")

    # --- sensors ---------------------------------------------------------
    def get_velocity(self) -> dict[str, float]:
        h = math.radians(self.actual_heading)
        return {"x": self.v * math.sin(h), "y": self.v * math.cos(h)}

    def get_location(self) -> dict[str, float]:
        return {"x": self.x, "y": self.y}

    def get_distance(self) -> float:
        return self.distance

    def get_speed(self) -> int:
        return self.speed

    def get_heading(self) -> int:
        return self.heading

    def __getattr__(self, name: str) -> Any:
        # Lights, matrix, IR and other sensors: accept and log, do nothing.
        if name.startswith("_"):
            raise AttributeError(name)

        def noop(*args: Any) -> None:
            if not name.startswith("get_"):
                self._spend()
            self._say(f"{name}{args}")

        return noop
