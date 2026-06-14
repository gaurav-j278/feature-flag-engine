import requests
import os

API_URL = "http://127.0.0.1:5000"


def get_config():
    return requests.get(f"{API_URL}/config").json()


while True:
    os.system("cls")

    config = get_config()

    print("=" * 40)
    print(" FEATURE FLAG MANAGER ")
    print("=" * 40)
    print()

    print(f"1. dark_mode           [{'ON' if config['dark_mode'] else 'OFF'}]")
    print(f"2. new_checkout        [{'ON' if config['new_checkout'] else 'OFF'}]")
    print(f"3. ai_recommendations  [{'ON' if config['ai_recommendations'] else 'OFF'}]")

    print()
    print("Q. Quit")
    print()

    choice = input("Select option: ").strip().lower()

    if choice == "q":
        break

    flag_map = {
        "1": "dark_mode",
        "2": "new_checkout",
        "3": "ai_recommendations"
    }

    if choice in flag_map:
        requests.post(
            f"{API_URL}/toggle",
            json={"flag": flag_map[choice]}
        )