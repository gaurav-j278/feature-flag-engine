import requests
import time
import os

API_URL = "http://127.0.0.1:5000"

while True:
    os.system("cls")

    config = requests.get(
        f"{API_URL}/config"
    ).json()

    print("=" * 40)
    print(" CLIENT APPLICATION ")
    print("=" * 40)
    print()

    for key, value in config.items():
        if isinstance(value, bool):

            status = (
               "ENABLED"
                if value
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
            print(f"{key:<25} {value}")

    time.sleep(2)