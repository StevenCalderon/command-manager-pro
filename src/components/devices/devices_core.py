import flet as ft

def get_devices():
    import subprocess

    try:
        result = subprocess.run(
            ["adb", "devices"],
            capture_output=True,
            text=True,
            check=False,
        )
    except Exception:
        return []

    devices = []
    for line in result.stdout.splitlines():
        line = line.strip()
        if not line or line.startswith("List of devices attached"):
            continue

        parts = line.split()
        if len(parts) >= 2 and parts[1] == "device":
            devices.append(parts[0])

    return devices


def get_emulator_port(device_var: ft.Text, terminal_output: ft.Text) -> str:
    device_id = device_var.value
    
    if device_id.startswith("emulator-"):
        port = device_id.split("-")[-1]
        return port
    
    terminal_output.value += "Cannot retrieve port from a device that is not an emulator.\n"
    return ""
