import requests
import os
from colorama import Fore, Style, init

init()

API_URL = "http://127.0.0.1:5000"


def get_config():
    return requests.get(f"{API_URL}/config").json()


while True:
    os.system("cls")

    config = get_config()

    flags = []
    total_flags = 0
    enabled_flags = 0
    config_vars = 0
    for value in config.values():
        if isinstance(value, bool):
           total_flags += 1

           if value:
               enabled_flags += 1
        else:
            config_vars += 1

    disabled_flags = total_flags - enabled_flags

    print("=" * 60)
    print("🚀 FEATURE FLAG & REMOTE CONFIGURATION MANAGER")
    print("=" * 60)
    print()

    print("Admin User : admin")
    print("Server     : ONLINE 🟢")
    print()

    print("📊 DASHBOARD SUMMARY")
    print("-" * 60)

    print(f"Total Feature Flags   : {total_flags}")
    print(f"Enabled Flags         : {enabled_flags}")
    print(f"Disabled Flags        : {disabled_flags}")
    print(f"Config Variables      : {config_vars}")

    print()

    print()
    print("-" * 60)
    print()

    print("FEATURE FLAGS")
    print("-" * 60)
    print(f"{'No.':<5}{'Feature Flag':<30}{'Status'}")
    print("-" * 60)
    idx = 1

    for key, value in config.items():
        if isinstance(value, bool):
            flags.append(key)

            if value:
                status = Fore.GREEN + "ON" + Style.RESET_ALL
            else:
                status = Fore.RED + "OFF" + Style.RESET_ALL

            print(f"[{idx}] {key:<30} {status}")

            idx += 1
    print()
    print("-" * 60)
    print("REMOTE CONFIGURATION")
    print("-" * 60)
    print(f"{'No.':<5}{'Name':<30}{'Value'}")
    print("-" * 60)

    for key, value in config.items():
        if not isinstance(value, bool):
            print(f"{key:<30} {value}")

    print()
    print("=" * 60)
    print("                 AVAILABLE ACTIONS")
    print("=" * 60)

    print("[A] ➜ Add Feature Flag")
    print("[D] ➜ Delete Feature Flag")
    print("[C] ➜ Add Config Variable")
    print("[E] ➜ Edit Config Variable")
    print("[X] ➜ Delete Config Variable")
    print("[R] ➜ Configure Rollout")
    print("[G] ➜ Configure User Groups")
    print("[Q] ➜ Quit")

    print("=" * 60)
    print()
    print()
    choice = input("Select option: ").strip().lower()

    if choice == "q":
        break


    elif choice == "a":
        name = input("Enter name: ").strip().lower()

        response = requests.post(
            f"{API_URL}/add_flag",
            json={"flag": name}
        )

        result = response.json()

        if "message" in result:
            print(f"\n✅ {result['message']}")
        else:
            print(f"\n❌ {result['error']}")

        input("\nPress Enter to continue...")
    elif choice == "x":
        name = input("Enter variable name: ").strip().lower()
        if name not in config:
            print("Variable not found.")
            input("Press Enter to continue...")
            continue
        if isinstance(config[name], bool):
            print("Use D for feature flags.")
            input("Press Enter to continue...")
            continue
        confirm = input(
            f"Delete '{name}'? (y/n): "
        ).lower()
        if confirm == "y":

            del config[name]

            response = requests.post(
                f"{API_URL}/update",
                json=config
            )

            result = response.json()

            if "message" in result:
                print(f"\n✅ {result['message']}")
            else:
                print(f"\n❌ {result['error']}")

            input("\nPress Enter to continue...")

        else:

            print("Deletion cancelled.")

            input("Press Enter to continue...")

        
    elif choice == "d":
        name = input("Enter name: ").strip().lower()
        if name not in flags:
            print("Flag not found.")
            input("Press Enter to continue...")
            continue
        confirm = input(
            f"Delete '{name}'? (y/n): "
        ).lower()
        if confirm=="y":
            response = requests.post(
                f"{API_URL}/delete_flag",
                json={"flag": name}
            )
            result = response.json()

            if "message" in result:
                print(f"\n✅ {result['message']}")
            else:
                print(f"\n❌ {result['error']}")

            input("\nPress Enter to continue...")
        else:
            print("Deletion cancelled.")
            input("Press Enter to continue...")

    
    elif choice=="e":
        name= input("Enter name: ").strip().lower()
        if name not in config:
            print("Variable not found.")
            input("Press Enter to continue...")
            continue
        if isinstance(config[name], bool):
            print("Use toggle for feature flags.")
            input("Press Enter to continue...")
            continue
        new_value = input("Enter new value: ")

        config[name] = new_value

        response = requests.post(
            f"{API_URL}/update",
            json=config
        )

        result = response.json()

        if "message" in result:
            print(f"\n✅ {result['message']}")
        else:
            print(f"\n❌ {result['error']}")

        input("\nPress Enter to continue...")

    elif choice=="c":
        name= input("Enter name: ").strip().lower()
        if name in config:
            if isinstance(config[name], bool):
                print("Variable name taken as feature flag. Choose different name")
                input("Press Enter to continue...")
            else:
                print("Variable name already used")
                input("Press Enter to continue...")
            continue
        value = input("Enter Value: ")
        config[name]= value
        response = requests.post(
            f"{API_URL}/update",
            json=config
        )

        result = response.json()

        if "message" in result:
            print(f"\n✅ {result['message']}")
        else:
            print(f"\n❌ {result['error']}")

        input("\nPress Enter to continue...")

    elif choice == "r":
        name = input("Enter feature flag: ").strip().lower()
        if name not in flags:
            print("Feature flag not found.")
            input("Press Enter to continue...")
            continue
        percent = int(input("Rollout percentage (0-100): "))
        if percent < 0 or percent > 100:
            print("Invalid percentage.")
            input("Press Enter to continue...")
            continue
        if "rollouts" not in config:
            config["rollouts"] = {}
        config["rollouts"][name] = percent

        response = requests.post(
            f"{API_URL}/update",
            json=config
        )

        result = response.json()

        if "message" in result:
            print(f"\n✅ {result['message']}")
        else:
            print(f"\n❌ {result['error']}")

        input("\nPress Enter to continue...")

    elif choice == "g":
        name = input("Enter feature flag: ").strip().lower()
        if name not in flags:
            print("Feature flag not found.")
            input("Press Enter to continue...")
            continue
        user_group = (input("enter group name: ").strip().lower())
        if "groups" not in config:
            config["groups"] = {}
        config["groups"][name] = user_group

        response = requests.post(
            f"{API_URL}/update",
            json=config
        )

        result = response.json()

        if "message" in result:
            print(f"\n✅ {result['message']}")
        else:
            print(f"\n❌ {result['error']}")

        input("\nPress Enter to continue...")

    elif choice.isdigit():
        choice = int(choice)

        if 1 <= choice <= len(flags):
            requests.post(
                f"{API_URL}/toggle",
                json={"flag": flags[choice - 1]}
            )