import psutil
import time
import os
from datetime import datetime


LOW_BATTERY_LIMIT = 20


def get_battery_info():
    battery = psutil.sensors_battery()

    if battery is None:
        return None

    return battery


def format_time(seconds):
    if seconds == psutil.POWER_TIME_UNLIMITED:
        return "Unlimited"

    if seconds == psutil.POWER_TIME_UNKNOWN:
        return "Unknown"

    hours = seconds // 3600
    minutes = (seconds % 3600) // 60

    return f"{hours} hours {minutes} minutes"


def display_battery():
    battery = get_battery_info()

    os.system("cls" if os.name == "nt" else "clear")

    print("=" * 55)
    print("              PYTHON BATTERY MONITOR")
    print("=" * 55)

    if battery is None:
        print("\nBattery information is not available.")
        print("This device may not have a supported battery.")
        return

    percentage = battery.percent
    charging = battery.power_plugged

    status = "Charging" if charging else "Discharging"
    charger = "Connected" if charging else "Disconnected"

    print("\nBATTERY INFORMATION")
    print("-" * 55)

    print(f"Battery Percentage : {percentage}%")
    print(f"Battery Status     : {status}")
    print(f"Charger Status     : {charger}")

    print("\nBATTERY TIME")
    print("-" * 55)

    if charging:
        print("Battery Time Left  : Not available while charging")
    else:
        print(f"Battery Time Left  : {format_time(battery.secsleft)}")

    print("\nBATTERY HEALTH STATUS")
    print("-" * 55)

    if percentage <= LOW_BATTERY_LIMIT:
        print("WARNING: Battery level is low!")
    else:
        print("Battery level is normal.")

    print("\nMONITORING INFORMATION")
    print("-" * 55)

    print(f"Last Updated : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("Refresh Rate : 5 seconds")

    print("\n" + "=" * 55)
    print("Press CTRL+C to stop monitoring.")


def monitor_battery():
    try:
        while True:
            display_battery()
            time.sleep(5)

    except KeyboardInterrupt:
        print("\n\nBattery monitoring stopped.")


if __name__ == "__main__":
    monitor_battery()