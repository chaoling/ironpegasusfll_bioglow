from pybricks.hubs import PrimeHub
from pybricks.parameters import Direction, Port, Stop, Color, Button
from pybricks.pupdevices import ColorSensor, Motor
from pybricks.robotics import DriveBase
from pybricks.tools import multitask, wait, StopWatch, run_task
from run1 import run1
from run2 import run2
from run3 import run3
from run4 import run4
from run5 import run5
from run6 import run6

prime_hub = PrimeHub()
dmA = Motor(Port.A, Direction.COUNTERCLOCKWISE)
dmE = Motor(Port.E, Direction.CLOCKWISE)
db = DriveBase(dmA, dmE, 62.4, 148)
amBl = Motor(Port.B, Direction.COUNTERCLOCKWISE)
amFr = Motor(Port.F, Direction.CLOCKWISE)
csCl = ColorSensor(Port.C)
csDr = ColorSensor(Port.D)

# The main program starts here.
"""
Assign values for colors
red = 0
yellow = 1
green = 2
blue = 3
magenta = 4

Assign Values for runs
       L,R
run1 = 0,0
run2 = 0,1
run3 = 0,2
run4 = 0,3
run5 = 0,4
run6 = 1,0
"""

prime_hub.system.set_stop_button(Button.BLUETOOTH)
while True:
    if csCl.color() == Color.RED and csDr.color() == Color.RED: #00, 1
        while not Button.CENTER in prime_hub.buttons.pressed():
            wait(0)
        prime_hub.display.number(1)
        run1(prime_hub, dmA, dmE, db, amBl, amFr, csCl, csDr)
    elif csCl.color() == Color.RED and csDr.color() == Color.YELLOW: #01, 2
        while not Button.CENTER in prime_hub.buttons.pressed():
            wait(0)
        prime_hub.display.number(2)
        run2(prime_hub, dmA, dmE, db, amBl, amFr, csCl, csDr)
    elif csCl.color() == Color.RED and csDr.color() == Color.GREEN: #02, 3
        while not Button.CENTER in prime_hub.buttons.pressed():
            wait(0)
        prime_hub.display.number(3)
        run3(prime_hub, dmA, dmE, db, amBl, amFr, csCl, csDr)
    elif csCl.color() == Color.YELLOW and csDr.color() == Color.YELLOW: #11, 4
        while not Button.CENTER in prime_hub.buttons.pressed():
            wait(0)
        prime_hub.display.number(4)
        run4(prime_hub, dmA, dmE, db, amBl, amFr, csCl, csDr)
    elif csCl.color() == Color.YELLOW and csDr.color() == Color.GREEN: #12, 5
        while not Button.CENTER in prime_hub.buttons.pressed():
            wait(0)
        prime_hub.display.number(5)
        run5(prime_hub, dmA, dmE, db, amBl, amFr, csCl, csDr)
    elif csCl.color() == Color.YELLOW and csDr.color() == Color.BLUE: #13, 6
        while not Button.CENTER in prime_hub.buttons.pressed():
            wait(0)
        prime_hub.display.number(6)
        run6(prime_hub, dmA, dmE, db, amBl, amFr, csCl, csDr)
