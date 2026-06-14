import requests
import os

API_URL = "http://127.0.0.1:5000"


def get_config():
    return requests.get(f"{API_URL}/config").json()


while True:
    os.system("cls")

    config = get_config()

    flags = []

    print("=" * 40)
    print(" FEATURE FLAG MANAGER ")
    print("=" * 40)
    print()

    idx = 1

    for key, value in config.items():
        if isinstance(value, bool):
            flags.append(key)

            status = "ON" if value else "OFF"

            print(f"{idx}. {key:<20} [{status}]")

            idx += 1
    print()
    print("-"*40)
    print()
    print("Q. Quit")
    print("A. add flag")
    print("D. delete flag")
    print()
    print("="*40)
    choice = input("Select option: ").strip().lower()

    if choice == "q":
        break
    if choice == "a":
        name = input("Enter name: ").strip().lower()

        response = requests.post(
            f"{API_URL}/add_flag",
            json={"flag": name}
        )

        print(response.json())
        input("Press Enter to continue...")
    if choice == "d":
        name = input("Enter name: ").strip().lower()

        response = requests.post(
            f"{API_URL}/delete_flag",
            json={"flag": name}
        )
        print(response.json())
        input("Press Enter to continue...")
    if choice.isdigit():
        choice = int(choice)

        if 1 <= choice <= len(flags):
            requests.post(
                f"{API_URL}/toggle",
                json={"flag": flags[choice - 1]}
            )