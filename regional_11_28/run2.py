from pybricks.parameters import Direction, Port, Stop, Color, Button
from pybricks.tools import multitask, wait, StopWatch, run_task
from safe import run_angle_safe, run_angle_safe_async, safe_turn

def run2(prime_hub, dmA, dmE, db, amBl, amFr, csCl, csDr):
    db.use_gyro(True)
    prime_hub.display.char("R")
    db.settings(straight_speed=1080)
    db.settings(turn_rate=800)
    db.settings(turn_acceleration=450)
    db.straight(10)
    safe_turn(db, 46)
    db.straight(430)
#=== Take seed from Exploding Seeds =============================================
    run_angle_safe(amBl, 1000, 265)
    db.settings(straight_speed=900)
    db.straight(-420)
    safe_turn(db, 44)
#=== Lower speed and lift Drone Survey Drone ====================================
    db.settings(straight_speed=350)
    db.straight(550)
#=== Return to Left Launch Area =================================================
    db.settings(straight_speed=1080, straight_acceleration=10000)
    db.straight(-600)

if __name__ == "__main__":
    from pybricks.hubs import PrimeHub
    from pybricks.parameters import Direction, Port
    from pybricks.pupdevices import ColorSensor, Motor
    from pybricks.robotics import DriveBase
    prime_hub = PrimeHub()
    dmA = Motor(Port.A, Direction.COUNTERCLOCKWISE)
    dmE = Motor(Port.E, Direction.CLOCKWISE)
    db = DriveBase(dmA, dmE, 62.4, 148)
    amBl = Motor(Port.B, Direction.COUNTERCLOCKWISE)
    amFr = Motor(Port.F, Direction.CLOCKWISE)
    csCl = ColorSensor(Port.C)
    csDr = ColorSensor(Port.D)
    run2(prime_hub, dmA, dmE, db, amBl, amFr, csCl, csDr)
