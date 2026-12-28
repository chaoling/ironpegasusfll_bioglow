from pybricks.parameters import Direction, Port, Stop, Color, Button
from pybricks.tools import multitask, wait, StopWatch, run_task
from safe import run_angle_safe, run_angle_safe_async, safe_turn

def run7(prime_hub, dmA, dmE, db, amBl, amFr, csCl, csDr):
    db.settings(straight_speed=1080)
    db.settings(straight_acceleration=450)
    db.settings(turn_rate=800)
    db.settings(turn_acceleration=450)
    db.straight(700)
    db.turn(45)
    db.straight(125)
    amBl.run_angle(200, 500)
    #------------------------put keystone species---------------------------
    amBl.run_angle(-600, 470)
    db.straight(-90)
    amFr.run_angle(500,490)
    db.turn(35)
    db.straight(100)
    amFr.run_angle(500,-180)
    #-----------------------put cane up-------------------------------------
    db.straight(-500)
    db.turn(-40)
    db.settings(straight_speed=100)
    amFr.run_angle(500,45)
    db.straight(210)
    amFr.run_angle(500,-500)
    db.settings(straight_speed=1080)
    db.straight(-145)
    db.turn(90)
    db.straight(900)

if __name__ == "__main__":
    from pybricks.hubs import PrimeHub
    from pybricks.parameters import Direction, Port, Stop
    from pybricks.pupdevices import ColorSensor, Motor
    from pybricks.robotics import DriveBase
    from pybricks.tools import multitask, wait, StopWatch, run_task
    prime_hub = PrimeHub()
    dmA = Motor(Port.A, Direction.COUNTERCLOCKWISE)
    dmE = Motor(Port.E, Direction.CLOCKWISE)
    db = DriveBase(dmA, dmE, 62.4, 148)
    amBl = Motor(Port.B, Direction.COUNTERCLOCKWISE)
    amFr = Motor(Port.F, Direction.CLOCKWISE)
    csCl = ColorSensor(Port.C)
    csDr = ColorSensor(Port.D)
    run7(prime_hub, dmA, dmE, db, amBl, amFr, csCl, csDr)
