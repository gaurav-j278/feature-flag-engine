import requests
import time
import os

API_URL = "http://127.0.0.1:5000"
USER_ID = 7
USER_GROUP = "beta"
while True:
    os.system("cls")

    config = requests.get(
        f"{API_URL}/config"
    ).json()

    rollouts = config.get("rollouts", {})
    groups = config.get("groups", {})
    
    print("=" * 40)
    print(" CLIENT APPLICATION ")
    print("=" * 40)
    print()

    for key, value in config.items():

        if isinstance(value, bool):

            actual_value = value

            if key in rollouts:

                rollout_percent = rollouts[key]

                actual_value = (
                    value and
                    (USER_ID % 100 < rollout_percent)
                )
            if key in groups:
                actual_value = (
                    actual_value and
                    USER_GROUP in groups[key]
                )

            status = (
                "ENABLED"
                if actual_value
                else "DISABLED"
            )

            print(
                f"{key:<25} {status}"
            )

    print()
    print("CONFIG VARIABLES")
    print("-" * 40)

    for key, value in config.items():

        if not isinstance(value, bool):

            if key in ("rollouts", "groups"):
                continue

            print(
                f"{key:<25} {value}"
            )

    print()
    print(f"USER ID: {USER_ID}")

    time.sleep(2)