from pybricks.parameters import Direction, Port, Stop, Color, Button
from pybricks.tools import multitask, wait, StopWatch, run_task
from safe import run_angle_safe, run_angle_safe_async, safe_turn

# New attachment for biocentric architecture
# Finish the biocentric architecture mission from side.

def run3(prime_hub, dmA, dmE, db, amBl, amFr, csCl, csDr):
    db.use_gyro(True)
    db.settings(straight_speed=980)
    db.settings(straight_acceleration=450)
    db.settings(turn_rate=800)
    db.settings(turn_acceleration=450)
    async def rotate_arm():
        await multitask(
            db.straight(300),
            run_angle_safe_async(amBl, 1800, 430),
        )
#=== Lift Nesting Hatch ====================================================
    run_task(rotate_arm())
    async def pull():
        await multitask(
            run_angle_safe_async(amFr, 400, -360),
            run_angle_safe_async(amBl, 1000, -180),
        )
#=== Push in Skylight and Compost Hatch ====================================
    run_task(pull())
    db.straight(-70)
    run_angle_safe(amFr, 400, 300)
    db.straight(-290)
    db.turn(15, absolute=True)
    db.straight(200)
    async def turn_and_lift_arm():
        await multitask(
            db.turn(35),
            run_angle_safe_async(amFr, 400, -300),
        )
    run_task(turn_and_lift_arm())
    db.straight(270)
#=== Get Window to the Past seed ===========================================
    run_angle_safe(amFr, 300, 150)
    # db.straight(50)
    db.turn(-50)
#=== Go to left launch area ================================================
    db.settings(straight_speed=1080)
    db.settings(straight_acceleration=10000)
    db.settings(turn_acceleration=5000)
    db.straight(1350)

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
    run3(prime_hub, dmA, dmE, db, amBl, amFr, csCl, csDr)
