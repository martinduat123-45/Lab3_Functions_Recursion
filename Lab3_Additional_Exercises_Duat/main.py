from access_control import compute_access_level, validate_access
from main_engine import signal_shutdown, process_stream

# Required Inputs
SEED_NUM = 4                 # Last digit of your student number
FAVORITE_ARTIST = "OLIVIA RODRIGO"    # Must be uppercase

CONTROL_NUM = max(1, SEED_NUM)

def main():

    print("===== EXERCISE 1: AUTHORIZATION SYSTEM =====")
    access_level = compute_access_level(CONTROL_NUM, FAVORITE_ARTIST)
    decision = validate_access(access_level, CONTROL_NUM)
    print("CONTROL_NUM Used:", CONTROL_NUM)
    print("FAVORITE_ARTIST Length:", len(FAVORITE_ARTIST))
    print("Computed Access Level:", access_level)
    print("Threshold Applied:", CONTROL_NUM * 5)
    print("Final Authorization Decision:", decision)

    print("\n===== EXERCISE 2: SIGNAL SHUTDOWN =====")
    power = CONTROL_NUM + len(FAVORITE_ARTIST)
    print("CONTROL_NUM Used:", CONTROL_NUM)
    print("Initial Signal Strength:", power)
    total_calls = signal_shutdown(power)
    print("Base Case Condition: power == 0")
    print("Total Recursive Calls:", total_calls)

    print("\n===== EXERCISE 3: STREAMING MEDIA ANALYTICS =====")
    limit = CONTROL_NUM + len(FAVORITE_ARTIST)
    print("CONTROL_NUM Used:", CONTROL_NUM)
    print("FAVORITE_ARTIST Used:", FAVORITE_ARTIST)
    print("Computed Stream Limit:", limit)
    process_stream(limit)


if __name__ == "__main__":
    main()