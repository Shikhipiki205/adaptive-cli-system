import platform
import socket
from datetime import datetime

display_mode = "Normal"


def show_system_information():
    print("\n--- System Information ---")
    print("Operating System:", platform.system())
    print("OS Version:", platform.version())
    print("Processor:", platform.processor())
    print("Architecture:", platform.machine())
    print("Python Version:", platform.python_version())


def check_internet():
    print("\n--- Internet Diagnostic ---")

    try:
        socket.create_connection(("8.8.8.8", 53), timeout=3)
        print("Internet connection: Available")
    except OSError:
        print("Internet connection: Not available")


def show_date_time():
    current_time = datetime.now()

    print("\n--- Date and Time ---")
    print("Date:", current_time.strftime("%d-%m-%Y"))
    print("Time:", current_time.strftime("%I:%M:%S %p"))


def change_display_mode():
    global display_mode

    print("\n1. Normal Mode")
    print("2. Compact Mode")

    choice = input("Select display mode: ")

    if choice == "1":
        display_mode = "Normal"
        print("Normal mode selected.")

    elif choice == "2":
        display_mode = "Compact"
        print("Compact mode selected.")

    else:
        print("Invalid choice.")


def main():
    while True:
        print("\n================================")
        print(" Adaptive System Diagnostics Tool")
        print(" Display Mode:", display_mode)
        print("================================")

        print("1. View System Information")
        print("2. Check Internet Connection")
        print("3. View Date and Time")
        print("4. Change Display Mode")
        print("5. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            show_system_information()

        elif choice == "2":
            check_internet()

        elif choice == "3":
            show_date_time()

        elif choice == "4":
            change_display_mode()

        elif choice == "5":
            print("\nExiting the application...")
            break

        else:
            print("\nInvalid choice. Please try again.")


main()