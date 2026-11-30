from pybricks.parameters import Direction, Port, Stop, Color, Button
from pybricks.tools import multitask, wait, StopWatch, run_task
from safe import run_angle_safe, run_angle_safe_async, safe_turn


def run1(prime_hub, dmA, dmE, db, amBl, amFr, csCl, csDr):
    db.use_gyro(True)
    prime_hub.display.char("R")
    db.settings(straight_speed=1080)
    db.settings(turn_rate=800)
    db.settings(turn_acceleration=450)
    db.straight(300)
    db.straight(-200)
    #=== Push down Research Flag on Flip the Rock ==================================
    db.settings(straight_speed=1080)
    db.turn(60)
    db.straight(292)
    db.turn(-60)
    run_angle_safe(amBl, 700,-150)
    #=== Lower arm to do Reaching Roots ============================================
    db.straight(430)
    wait(200)
    run_angle_safe(amBl, 500,80)
    run_angle_safe(amBl, 500,-55)
    run_angle_safe(amBl, 1800,170)
    db.straight(-150)
    db.turn(90)
    prime_hub.display.char("B")
    db.straight(307)
    run_angle_safe(amBl, 500,-165)
    db.turn(-90)
    db.straight(200) 
    #=== Lower arm to do Tangled ===================================================
    prime_hub.display.char("V")
    run_angle_safe(amBl, speed=500, rotation_angle=120)
    prime_hub.display.char("B")
    #=== Lift the Vine off the Tree ================================================
    db.settings(straight_speed=1080, straight_acceleration=10000)
    db.straight(-110)
    db.turn(45)
    db.straight(-800)



def run1_backup(prime_hub, dmA, dmE, db, amBl, amFr, csCl, csDr):
    db.use_gyro(True)
    db.settings(straight_speed=1000)
    db.settings(turn_rate=800)
    db.settings(turn_acceleration=450)
#=== Push down Research Flag on Flip the Rock ==================================
    db.straight(300)
    db.straight(-200)
    db.turn(60)
    db.straight(285)
    db.turn(-60)
#=== Lower arm to do Reaching Roots ============================================
    run_angle_safe(amBl, 700, -150)
    db.straight(410)
#=== Extend roots on Reaching Roots ============================================
    run_angle_safe(amBl, 500, 140)
    run_angle_safe(amBl, 500, -110)
    run_angle_safe(amBl, 1800, 200)
    db.straight(-295)
    db.turn(55)
    db.straight(390)
#=== Lower arm to do Tangled ===================================================
    run_angle_safe(amBl, 500, -160)
    db.turn(-55)
    db.straight(85)
#=== Lift the Vine off the Tree ================================================
    run_angle_safe(amBl, 1000, 80)
    db.straight(-100)
    db.settings(straight_acceleration=10000)
    db.turn(45)
    db.straight(-800)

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
    run1(prime_hub, dmA, dmE, db, amBl, amFr, csCl, csDr)
