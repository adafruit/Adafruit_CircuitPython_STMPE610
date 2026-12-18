# SPDX-FileCopyrightText: 2022 CedarGroveMakerStudios for Adafruit Industries
# SPDX-License-Identifier: MIT

"""
Simple painting demo that draws on an Adafruit 2.4" TFT FeatherWing
display (#3315) with the STMPE610 resistive touch controller.
"""

import sys

import board
import digitalio
import displayio
import supervisor
from adafruit_rgb_display import color565, ili9341

import adafruit_stmpe610

# Release any display and its resources kept from an earlier run.
if sys.implementation.version[0] < 11:
    displayio.release_displays()
elif supervisor.runtime.display:
    supervisor.runtime.display.deinit()

# Instantiate the 2.4" 320x240 TFT FeatherWing Display(#3315).
cs_pin = digitalio.DigitalInOut(board.D9)
dc_pin = digitalio.DigitalInOut(board.D10)
display = ili9341.ILI9341(board.SPI(), cs=cs_pin, dc=dc_pin)
# Show the REPL and errors on this display.
if sys.implementation.version[0] >= 11:
    supervisor.runtime.display = display

# Fill the screen with black!
display.fill(color565(0, 0, 0))

# Instantiate the touchpad
ts_cs_pin = digitalio.DigitalInOut(board.D6)
ts = adafruit_stmpe610.Adafruit_STMPE610_SPI(
    board.SPI(),
    ts_cs_pin,
    calibration=((350, 3500), (350, 3500)),
    size=(display.width, display.height),
    disp_rotation=90,
    touch_flip=(True, True),
)

while True:
    point = ts.touch_point
    if point:
        # Display the touched point
        x = point[0]
        y = point[1]
        display.fill_rectangle(x - 2, y - 2, 4, 4, color565(255, 0, 0))
