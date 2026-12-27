from pybricks.parameters import Direction, Port, Stop, Color, Button
from pybricks.tools import multitask, wait, StopWatch, run_task
from safe import run_angle_safe, run_angle_safe_async, safe_turn

def run3t(prime_hub, dmA, dmE, db, amBl, amFr, csCl, csDr):
    db.use_gyro(True)
    prime_hub.display.char("R")
    db.settings(straight_speed=1080)
    db.settings(turn_rate=800)
    db.settings(straight_acceleration=500)
    db.settings(turn_acceleration=500)
    db.straight(500)
    db.straight(-150)
    db.turn(45, absolute=True)
    db.straight(400)
    db.turn(-43)
    db.straight(345)
    wait(2500) # Delete when run is finished
    amFr.run_angle(500, -1400)
#=== Do Reaching Roots and scan for Katydid ==============================
    # wait(750)
    # run_angle_safe(amBl, 150, 200)
    # run_angle_safe(amBl, 1800, 100)
#=== Go to Right Launch Area =============================================
    # db.settings(straight_acceleration=10000)
    # db.settings(turn_acceleration=1000)
    # db.straight(-900)
    # db.turn(15)
    # db.straight(-150)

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
    run3t(prime_hub, dmA, dmE, db, amBl, amFr, csCl, csDr)