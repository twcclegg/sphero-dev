"""BOLT+ LCD command IDs, kept free of spherov2 so the simulator needs no robot library."""


class Display:
    SET_COLOR = 0x02
    SET_TEXT = 0x03
    CLEAR = 0x07
    SET_ROTATION = 0x0B
    SET_ANIMATION = 0x10
    SET_LIVE_SENSOR = 0x14
