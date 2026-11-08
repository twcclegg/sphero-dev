# Sphero Edu API reference

The Sphero Edu command set, grouped by topic. The same names work in both
runtimes:

- **Edu app**: call as globals, `await` the ones marked ⏱.
- **Desktop (spherov2)**: call as `api.name(...)`; ⏱ calls block until done.

Sources: Sphero's Edu docs (`sphero.docsapp.io`) as reproduced in the
spherov2 `SpheroEduAPI` docstrings. Robot columns show where a command
applies; anything not marked applies to all rolling robots.

## Movement

| Command | Notes |
|---|---|
| ⏱ `roll(heading, speed, duration)` | Heading 0-360°, speed -255..255, then stops |
| `set_speed(speed)` | -255..255, persists until changed |
| `set_heading(heading)` | Degrees. 0 = aimed direction, 90 right, 180 back, 270 left |
| `stop_roll(heading=None)` | Speed to 0 |
| ⏱ `spin(angle, duration)` | Degrees over seconds. With `set_speed` first, drives an arc |
| `raw_motor(left, right, duration)` | Direct motor power -255..255, bypasses heading control |
| `set_stabilization(on)` | Turn off to free-spin the shell (e.g. as a controller) |
| `reset_aim()` | Current direction becomes 0° |
| `calibrate_compass()` / `set_compass_direction(deg)` | BOLT only |

## Lights

| Command | Robots | Notes |
|---|---|---|
| `set_main_led(color)` | all | On BOLT, fills the whole 8x8 matrix |
| `set_back_led(color or brightness)` | all | Blue tail light on older robots |
| `set_front_led(color)` | BOLT, RVR | |
| ⏱ `fade(from, to, duration)` | all | |
| ⏱ `strobe(color, period, count)` | all | |

## BOLT+ LCD screen (128x128)

BOLT+ only. These use the whole screen, so prefer them to the matrix calls on
a BOLT+ (matrix calls draw 8x8 dots in the middle of it). There is no command
to draw single pixels or show custom pictures on the LCD.

| Command | Notes |
|---|---|
| `set_display_color(color)` | Fills the whole screen |
| `set_display_text(text, text_color, background_color, font)` | font 0 = normal (6 lines of 10 characters), 1 = large (5 lines of 7). No wrapping: put `\\n` where lines should break. ISO 8859-1 characters |
| `clear_display()` | Screen off; clears matrix content too |
| `set_display_rotation(degrees)` | 0, 90, 180 or 270, for what's drawn next |
| ⏱ `set_display_image(name)` | A built-in image, from the list below |
| ⏱ `set_display_animation(name, looping)` | `True` keeps looping while the program continues; `False` plays once and waits |
| `set_live_sensor_data(SensorDataType.VELOCITY)` | Live readout on the screen. Also `ORIENTATION`, `ACCELEROMETER`, `TOTAL_ACCELEROMETER`, `LOCATION`, `SPEED`, `GYROSCOPE`, `AMBIENT_LIGHT`; 0 turns it off |

Animations: airplane-animation, applause, automobile, bell-ringing, birthday-cake-animation, bubbles-pop, butterfly-animation, car-driving-highway, check-mark-button, clapper-board, clock-animation, coin-flip, confetti, curtain-closing, curtain-opening, damage, dice-rolling, driving-arrow-1a, driving-arrow-1b, driving-arrow-1c, driving-arrow-2a, driving-arrow-2b, driving-arrow-2c, driving-arrow-3a, driving-arrow-3b, driving-arrow-3c, driving-speedline, explosions, fire-animation, fireworks, fireworks-2, fish-animation, ghost-animation, globe, handshake-animation, helicopter-animation, honeybee-animation, horse-animation, kangaroo-animation, lasers, light-bulb-animation, loading-bar, owl-animation, padlock-locking, padlock-unlocking, penguin-animation, pointing-up, potion, prohibited-animation, rainbow-color-fade, red-alarm, roboteye-angry, roboteye-blink, roboteye-dizzy, roboteye-giggle, roboteye-look-side, roboteye-love, roboteye-surprised, roboteye-suspicious, roboteye-teary, rooster-animation, signal-blast, signal-receive, snake-animation, snowman-animation, sparkles, sun-animation, thumbs-up-animation, train-animation, volcano-animation, warning-animation, waves, waving-animation, weather-rain, weather-snow, weather-tornado, weather-wind

Images: 8-ball, airplane, alarm-clock, ambulance, amusement-park, angry, ant, antenna, antenna-bars, apple, arctic, arrow, arrow-2-way, arrow-45, arrow-90-left, arrow-90-right, baby-chick, badger, badminton, ballet, balloon, bandage, baobab-tree, baseball, basketball, bat, beach, beans, bear, bear-face, beetle, bell-pepper, bicycle, biohazard, birthday-cake, bison, black-bird, black-cat, blossom, blue-bird, blueberries, boar-face, boat, book, bouquet, bowling, boxing, branch, bread, bright-button, brightness1, brightness2, brightness3, broccoli, brontosaurus, bronze-medal, broom, bubbles, bus, butterfly, butterfly-eggs, cactus, camel, camping, candle, candy, canoe, car, carrot, cassava, castle, cat, cat-face, caterpillar, chair, chart-decreasing, chart-increasing, check-mark, cheese, cheetah, chicken, chicken-egg, chipmunk, chrysalis, city, clapping-hands, clapping-hands-1, clapping-hands-2, clapping-hands-3, clown, coconut, coffee, coin-heads, coin-tails, cold, comet, compass, confused, cookie, coral, corn, cow, cow-face, crab, crayon, crescent-moon, cricket, cricket-bat, crocodile, cross-mark, crossed-fingers, crossed-fingers-1, crossed-fingers-2, crossed-fingers-3, crown, crutch, crying, crystal-ball, cupcake, curry-rice, deciduous-tree, deer, delivery-truck, department-store, desert, desktop-computer, dice-1, dice-2, dice-3, dice-4, dice-5, dice-6, dim-button, disco-ball, division-sign, dizzy, dodo, dog, dog-face, dolphin, donkey, door, doughnut, downcast, dragon, duck, dumpling, eagle, earth, eight-oclock, eject, elephant, elephant-face, eleven-oclock, envelope, equals-sign, evergreen-tree, exclamation-balloon, exploding-head, explosion, expressionless, factory, falafel, fallen-leaves, farm, fast-forward, feather, fern, fire, fire-engine, first-quarter-moon, fish, five-oclock, flag-waving-checkered, flag-waving-green, flag-waving-red, flamingo, flashlight, flatbread, flushed, fly, flying-disc, fog, football, forest, four-leaf-clover, four-oclock, fox, fox-face, fried-egg, frog, frog-eggs, frog-face, frowning, full-moon, garlic, gear, gem, genie-1, genie-2, genie-3, ghost, giraffe, goat, gold-medal, golf, goose, gorilla, grapes, grimacing, grinning, guitar, hamburger, hamster-face, hand, hand-1, hand-2, hand-3, hand-over-mouth, handshake, handshake-1, handshake-2, handshake-3, hatching-chick, heart, heart-0, heart-1, heart-2, heart-3, heart-eyes, hedgehog, helicopter, hibiscus, high-speed-train, hippopotamus, honeybee, horse, horse-face, hospital, hot, hot-pepper, hotel, house, hugging, humming-bird, hundred-points, hyacinth, ice-cream, ice-hockey, indi-bot, injured, island, jack-o-lantern, jellyfish, jupiter, kangaroo, key, koala-face, lacrosse, ladder, lady-beetle, laptop-computer, last-quarter-moon, leaves, lemon, leopard, lettuce, light-bulb, lightning-bolt, lion, lion-face, lizard, llama, loading-bar0, loading-bar1, loading-bar2, loading-bar3, lobster, locked-padlock, log, lollipop, loop, loop-once, lotus, loudly-crying, mage-1-a, mage-1-b, mage-1-c, mage-1-d, mage-2-a, mage-2-b, mage-2-c, mage-2-d, mage-3-a, mage-3-b, mage-3-c, mage-3-d, magnet, magnifying-glass, mailbox, mammoth, mango, mangrove-tree, maple-leaf, mars, martial-arts, mature-soybean-plant, mature-tomato-plant, medical-mask, melon, mercury, microphone, milk, minus-sign, mobile-phone, money-bag, monkey, monkey-face, monocle, moose-face, mosquito, motor-boat, motor-scooter, motorcycle, motorized-wheelchair, mountain-cableway, mountains, mouse, mouse-face, multiplication-sign, muscle-arm, muscle-arm-1, muscle-arm-2, muscle-arm-3, mushroom, music-note, nauseated, neighborhood, neptune, nest, nest-with-eggs, new-moon, next-icon, nine-oclock, no-entry, number-0, number-1, number-10, number-2, number-3, number-4, number-5, number-6, number-7, number-8, number-9, nut-and-bolt, ocean, octopus, one-oclock, onion, orange, orangutan, ostrich, otter, owl, ox, package, palm-tree, pancakes, panda, panda-face, paper-hand, paper-hand-1, paper-hand-2, paper-hand-3, paperclip, park, parrot, party-popper, partying, passenger-ship, pasta, pause, paw-prints, peacock, peanuts, pear, pen, pencil, penguin, performing-arts, piano-keys, pickup-truck, pie, pin, pinata, pineapple, ping-pong, pizza, play, play-or-pause, playground, pleading, plus-sign, pluto, pointing-finger, pointing-finger-1, pointing-finger-2, pointing-finger-3, polar-bear, polar-bear-face, poodle, popcorn, potato, poultry-leg, pretzel, probing-cane, prohibited, rabbit, rabbit-face, raccoon, raccoon-face, racing-car, radioactive, rain-drop, rainbow, raised-eyebrow, raising-hands, raising-hands-1, raising-hands-2, raising-hands-3, ram, ramen, rat, record, recycling-symbol, relieved, restart, restaurant, rhinoceros, rice, river, robot, rock, rock-hand, rock-hand-1, rock-hand-2, rock-hand-3, rocket-ship, rolling-eyes, rooster, rose, rotfl, rugby-football, rvr-bot, sad, sailboat, salad, sandwich, saturn, savanna, saw, school, scissors, scissors-hand, scissors-hand-1, scissors-hand-2, scissors-hand-3, scooter, scorpion, screwdriver, scroll, seal, seven-oclock, shark, shaved-ice, sheep, shell, shield, shrimp, shrub, shuffle, shushing, silver-medal, six-oclock, skateboard, skis, skunk, sleeping, slightly-smiling, sloth, small-airplane, smiling, smiling-eyes, snail, snake, sneezing, snowflake, snowman, soccer-ball, soda, sorghum, soup, soybean-flower, soybean-germination, soybean-seeds, sparkles-icon, speaker-high-volume, speaker-low-volume, speaker-medium-volume, speech-balloon, speedboat, sphero, sphero-angry, sphero-bored, sphero-bright-idea, sphero-laughing, sphero-sad, sphero-sleeping, sphero-smiling, sphero-sunglasses, spider, squid, squinting-with-tongue, squirrel, stadium, star, star-struck, stegosaurus, stethoscope, stop, stop-light-green, stop-light-red, stop-light-yellow, stop-sign, store, straight-ruler, strawberry, sun, sunflower, sunglasses, sushi, suv, swan, sweet-potato, swimming, t-rex, taco, tadpole, tadpole-with-legs, tamale, taxi, tea, tears-of-joy, television, ten-oclock, tennis-ball, thermometer, thinking, thought-balloon, three-leaf-clover, three-oclock, thumbs-down, thumbs-down-1, thumbs-down-2, thumbs-down-3, thumbs-up, thumbs-up-1, thumbs-up-2, thumbs-up-3, tiger, tiger-face, tired, tomato, tomato-flower, tomato-seeds, toolbox, toothbrush, tornado, tractor, train-car, train-locomotive, triangular-ruler, triceratops, troll, trophy, tropical-fish, tulip, turkey, turtle, twelve-oclock, two-oclock, unamused, unicorn-face, unlocked-padlock, uranus, van, vase, velociraptor, venus, video-game-controller, volcano, volleyball, vs, waning-crescent-moon, waning-gibbous-moon, warning, water, water-buffalo, watermelon, wave, waving-hand, waving-hand-1, waving-hand-2, waving-hand-3, waxing-crescent-moon, waxing-gibbous-moon, weary, weather-cloudy, weather-lightning, weather-raining, weather-snowing, weather-sunny-and-cloudy, weather-sunny-and-raining, weather-thunderstorm, web, whale, wheat, wheelchair, winking, wireless, wolf, wolf-face, woozy, worm, worried, wrench, yam, yawning, young-soybean-plant, young-tomato-plant, zany, zebra, zipper-mouth, zoo, zzz

## BOLT LED matrix (8x8)

| Command | Notes |
|---|---|
| `set_matrix_pixel(x, y, color)` | x, y 0-7 |
| `set_matrix_line(x1, y1, x2, y2, color)` | |
| `set_matrix_fill(x1, y1, x2, y2, color)` | Filled box |
| `set_matrix_character(char, color)` | One character |
| ⏱ `scroll_matrix_text(text, color, fps, wait)` | |
| `set_matrix_rotation(rotation)` | |
| `clear_matrix()` | |
| `register_matrix_animation(...)`, `play_matrix_animation(id, loop)`, `pause_matrix_animation()`, `resume_matrix_animation()` | Frame animations |

## Sensors

| Command | Returns |
|---|---|
| `get_acceleration()` | `{x, y, z}` in g |
| `get_vertical_acceleration()` | g, -8..8 |
| `get_orientation()` | `{pitch, roll, yaw}` in degrees |
| `get_gyroscope()` | `{pitch, roll, yaw}` rotation rate, °/s |
| `get_velocity()` | `{x, y}` cm/s from the wheel encoders |
| `get_location()` | `{x, y}` cm from where the program started |
| `get_distance()` | Total cm travelled |
| `get_speed()` | The *target* speed you set, -255..255 (not measured) |
| `get_heading()` | The *target* heading |
| `get_luminosity()` | Lux (BOLT light sensor) |
| `get_compass_direction()` | BOLT, after calibration |

Sensor reads return the latest streamed value and may be `None` for the
first moments of a program.

## BOLT infrared (robot-to-robot)

`start_ir_broadcast(near, far)`, `start_ir_follow(near, far)`,
`start_ir_evade(near, far)`, their `stop_` counterparts, and
`send_ir_message(channel, intensity)`. Channels 0-7.

## Events

Event types: collision, freefall, landing, gyro max, charging, not charging,
IR message, color (RVR). In spherov2:

```python
from spherov2.sphero_edu import EventType

def on_hit(api):
    api.set_main_led(Color(255, 0, 0))

api.register_event(EventType.on_collision, on_hit)
```

In the Edu app the syntax differs; check Sphero's docs.

## Other robots

BB-8 / BB-9E / R2-D2 / R2-Q5 add `play_animation`, `play_sound`,
`set_dome_position`, `set_stance`, `set_waddle` and dome/holo-projector LEDs.
RVR adds side and headlight LEDs and a color sensor (`get_color`).
