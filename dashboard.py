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

    print("=" * 50)
    print("🚀 FEATURE FLAG & CONFIG MANAGER")
    print("=" * 50)
    print()

    print(f"Flags            : {total_flags}")
    print(f"Enabled Flags    : {enabled_flags}")
    print(f"Disabled Flags   : {disabled_flags}")
    print(f"Config Variables : {config_vars}")

    print()
    print("-" * 50)
    print()

    idx = 1

    for key, value in config.items():
        if isinstance(value, bool):
            flags.append(key)

            if value:
                status = Fore.GREEN + "ON" + Style.RESET_ALL
            else:
                status = Fore.RED + "OFF" + Style.RESET_ALL

            print(f"[{idx}] {key:<25} {status}")

            idx += 1

    print()
    print("CONFIG VARIABLES")
    print("-" * 50)

    for key, value in config.items():
        if not isinstance(value, bool):
            print(f"{key:<25} {value}")

    print()
    print("-" * 50)
    print("A - Add Flag")
    print("D - Delete Flag")
    print("E - Edit Config Variable")
    print("C - Add New Config Variable")
    print("X - Delete Config Variable")
    print("Q - Quit")
    print("-" * 50)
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

        print(response.json())
        input("Press Enter to continue...")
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

            print(response.json())

            input("Press Enter to continue...")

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
            print(response.json())
            input("Press Enter to continue...")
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

        print(response.json())
        input("Press Enter to continue...")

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

        print(response.json())
        input("Press Enter to continue...")

    elif choice.isdigit():
        choice = int(choice)

        if 1 <= choice <= len(flags):
            requests.post(
                f"{API_URL}/toggle",
                json={"flag": flags[choice - 1]}
            )