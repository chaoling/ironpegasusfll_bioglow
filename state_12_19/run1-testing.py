from pybricks.parameters import Direction, Port, Stop, Color, Button
from pybricks.tools import multitask, wait, StopWatch, run_task
from safe import run_angle_safe, run_angle_safe_async, safe_turn

def run1t(prime_hub, dmA, dmE, db, amBl, amFr, csCl, csDr):
    amFr.control.stall_tolerances(-250, 0.1)
    async def lift_attachment_arms():
        await multitask(
            amFr.run_until_stalled(-200),
            run_angle_safe_async(amBl, 1800, 250),
        )

    async def katydid_root():
        await multitask(
            run_angle_safe_async(amFr, 1800, 300),
            run_angle_safe_async(amBl, 400, -290),
        )

    db.use_gyro(True)
    prime_hub.display.char("R")
    db.settings(straight_speed=1080)
    db.settings(turn_rate=800)
    db.settings(straight_acceleration=500)
    db.settings(turn_acceleration=700)

    async def drive_to_mission():
        # Pass the coroutines directly to multitask. Do NOT call run_task()
        # here, because this function is already running inside run_task().
        await multitask(
            lift_attachment_arms(),
            db.straight(1000),
        )

    run_task(drive_to_mission())
#=== Do Reaching Roots and scan for Katydid ==============================
    run_task(katydid_root())
    wait(750)
    run_angle_safe(amBl, 150, 200)
    run_angle_safe(amBl, 1800, 100)
#=== Go to Right Launch Area =============================================
    db.settings(straight_acceleration=10000)
    db.settings(turn_acceleration=1000)
    db.straight(-900)
    db.turn(15)
    db.straight(-150)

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
    run1t(prime_hub, dmA, dmE, db, amBl, amFr, csCl, csDr)