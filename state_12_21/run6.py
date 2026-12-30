from pybricks.parameters import Direction, Port, Stop, Color, Button
from pybricks.tools import multitask, wait, StopWatch, run_task
from safe import run_angle_safe, run_angle_safe_async, safe_turn

# Run for Forest Elder Cane and seeds
# Alignment - corner of Founder Edition
def run6(prime_hub, dmA, dmE, db, amBl, amFr, csCl, csDr):
    async def turn_arm():
        await multitask(
            run_angle_safe_async(amBl, 200, -150),
            run_angle_safe_async(amFr, 600, 400),
        )

    db.use_gyro(True)
    prime_hub.display.char("R")
    db.settings(straight_speed=1080)
    db.settings(straight_acceleration=500)
    db.settings(turn_rate=800)
    db.settings(turn_acceleration=450)
    db.straight(560)
#-----------------------Lift both left arm and right arm to get seed and lift the support tie--------------------------------------
    run_task(turn_arm())
    db.straight(-150)
    amFr.run_angle(600, -400)
    db.settings(straight_acceleration=10000)
    db.straight(-350)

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
    run6(prime_hub, dmA, dmE, db, amBl, amFr, csCl, csDr)
