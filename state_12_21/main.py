from pybricks.hubs import PrimeHub
from pybricks.parameters import Direction, Port, Color, Button
from pybricks.pupdevices import ColorSensor, Motor
from pybricks.robotics import DriveBase
from pybricks.tools import wait
import importlib


# Import run1() from run1.py, run2() from run2.py, etc.
runs = {}

for i in range(1, 9):
    name = f"run{i}"
    try:
        module = importlib.import_module(name)
        runs[name] = getattr(module, name)
    except ModuleNotFoundError as exc:
        if exc.name != name:
            raise  # Don't hide a missing dependency inside a run module.
        print(f"Skipping {name}.py: file not found")


prime_hub = PrimeHub()
dmA = Motor(Port.A, Direction.COUNTERCLOCKWISE)
dmE = Motor(Port.E, Direction.CLOCKWISE)
db = DriveBase(
    left_motor=dmA,
    right_motor=dmE,
    wheel_diameter=62.4,
    axle_track=148,
)
amBl = Motor(Port.B, Direction.COUNTERCLOCKWISE)
amFr = Motor(Port.F, Direction.CLOCKWISE)
csCl = ColorSensor(Port.C)
csDr = ColorSensor(Port.D)

prime_hub.system.set_stop_button(Button.BLUETOOTH)


# Map sensor color pairs to run numbers.
run_colors = {
    1: (Color.RED, Color.RED),
    2: (Color.RED, Color.YELLOW),
    3: (Color.RED, Color.GREEN),
    4: (Color.RED, Color.BLUE),
    5: (Color.YELLOW, Color.YELLOW),
    6: (Color.YELLOW, Color.GREEN),
    7: (Color.YELLOW, Color.BLUE),
    8: (Color.YELLOW, Color.MAGENTA),
}

# Include only runs whose files were imported successfully.
RUNS = {
    colors: (number, runs[f"run{number}"])
    for number, colors in run_colors.items()
    if f"run{number}" in runs
}

GYRO_RUNS = {number for number in run_colors if f"run{number}" in runs}


def read_run_selection():
    """Return a run selection only when both sensors show a loaded run."""
    return RUNS.get((csCl.color(), csDr.color()))


def wait_for_stable_selection():
    """Require the same valid sensor pair for three consecutive reads."""
    previous = None
    stable_count = 0

    while True:
        selection = read_run_selection()

        if selection is None:
            previous = None
            stable_count = 0
            prime_hub.display.char("-")
        elif selection == previous:
            stable_count += 1
            if stable_count >= 3:
                return selection
        else:
            previous = selection
            stable_count = 1

        wait(50)


def wait_for_center_press():
    while Button.CENTER not in prime_hub.buttons.pressed():
        wait(10)

    # Release the button before starting the run.
    while Button.CENTER in prime_hub.buttons.pressed():
        wait(10)


def wait_for_imu():
    prime_hub.display.char("G")
    while not prime_hub.imu.ready():
        wait(100)


def prepare_run(run_number):
    """Reset state so each run starts from a known drive-base reference."""
    if run_number in GYRO_RUNS:
        wait_for_imu()
        db.use_gyro(True)
    else:
        db.use_gyro(False)

    db.reset(distance=0, angle=0)


while True:
    run_number, run_function = wait_for_stable_selection()
    prime_hub.display.number(run_number)
    wait_for_center_press()

    prepare_run(run_number)

    run_function(
        prime_hub=prime_hub,
        dmA=dmA,
        dmE=dmE,
        db=db,
        amBl=amBl,
        amFr=amFr,
        csCl=csCl,
        csDr=csDr,
    )

    db.stop()
    db.use_gyro(False)
