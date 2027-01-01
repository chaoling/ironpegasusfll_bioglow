from pybricks.parameters import Stop
from pybricks.tools import multitask, wait, StopWatch

# Motor moves with stall detection and a timeout (default 2 seconds).
# If the motor gets stuck or takes too long, it stops and holds where it is,
# and the run moves on to the next step instead of hanging.


def run_angle_safe(motor, speed, rotation_angle, timeout=2000):
    """Use instead of motor.run_angle(...) in normal (non-async) code."""
    motor.run_angle(speed, rotation_angle, then=Stop.HOLD, wait=False)
    timer = StopWatch()
    while not motor.done():
        if motor.stalled() or timer.time() > timeout:
            motor.hold()
            return False
        wait(10)
    return True


async def _stall_guard(motor, timeout):
    timer = StopWatch()
    while timer.time() < timeout and not motor.stalled():
        await wait(10)


async def run_angle_safe_async(motor, speed, rotation_angle, timeout=2000):
    """Use instead of motor.run_angle(...) inside multitask / async code."""
    # race=True: whichever finishes first (the move or the guard) ends both.
    await multitask(
        motor.run_angle(speed, rotation_angle),
        _stall_guard(motor, timeout),
        race=True,
    )
    motor.hold()

def safe_turn(db, angle, absolute=False):
    db.turn(angle, absolute=absolute, wait=False)

    while not db.done():
        if db.stalled():
            db.stop()
            wait(100)
            return False
        wait(10)

    return True