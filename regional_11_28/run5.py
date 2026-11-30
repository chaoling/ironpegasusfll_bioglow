from pybricks.tools import wait
from safe import run_angle_safe

# Run for Forest Elder and keystone species
# Alignment - corner of Founder Edition

def safe_turn(db, angle, absolute=True):
    db.turn(angle, absolute=absolute, wait=False)

    while not db.done():
        if db.stalled():
            db.stop()
            wait(100)
            return False
        wait(10)

    return True

def run5(prime_hub, dmA, dmE, db, amBl, amFr, csCl, csDr):
    db.use_gyro(True)
    prime_hub.display.char("R")
    db.settings(straight_speed=1080)
    db.settings(straight_acceleration=450)
    db.settings(turn_rate=800)
    db.settings(turn_acceleration=450)
    db.turn(-3)
    db.straight(410)
    #=== Lower speed and get Forest Elder seed =================================
    db.settings(straight_speed=150)
    db.straight(110)
    #=== Raise Cane on Forest Elder ============================================
    db.turn(50)
    db.settings(straight_speed=150)
    db.straight(65)
    db.turn(26)
    db.settings(straight_speed=1080)
    db.straight(-80)
    db.turn(-27)
    db.straight(160)
    #=== Drop Keystone Species =================================================
    run_angle_safe(amBl, 130, 90)
    run_angle_safe(amBl, 100, -120)
    #=== Go back to Right Launch Area
    db.settings(straight_speed=1080, straight_acceleration=10000)
    db.straight(-120)
    db.turn(-43)
    db.straight(-650)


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
    run5(prime_hub, dmA, dmE, db, amBl, amFr, csCl, csDr)
