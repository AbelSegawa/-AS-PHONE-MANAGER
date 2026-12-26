
import os
import shutil
import subprocess
import sys
from pathlib import Path


def get_base_directory():
    if getattr(sys, "frozen", False):
        return Path(sys.executable).resolve().parent

    return Path(__file__).resolve().parents[1]


def find_tool(name):
    suffix = ".exe" if os.name == "nt" else ""

    locations = [
        get_base_directory() / "tools" / f"{name}{suffix}",
        Path(getattr(sys, "_MEIPASS", get_base_directory()))
        / "tools" / f"{name}{suffix}",
    ]

    for location in locations:
        if location.is_file():
            return str(location)

    return shutil.which(name)


def run_tool(name, arguments=None, timeout=90):
    executable = find_tool(name)

    if not executable:
        raise FileNotFoundError(
            f"{name} is not installed. "
            "See tools/README.md for setup instructions."
        )

    command = [executable] + (arguments or [])

    result = subprocess.run(
        command,
        capture_output=True,
        text=True,
        timeout=timeout,
        errors="replace",
        creationflags=getattr(
            subprocess, "CREATE_NO_WINDOW", 0
        )
    )

    if result.returncode != 0:
        error = result.stderr.strip() or result.stdout.strip()

        raise RuntimeError(
            error or f"{name} failed with code {result.returncode}"
        )

    return result.stdout.strip()


def list_devices():
    output = run_tool("idevice_id", ["-l"], timeout=30)

    return [
        item.strip()
        for item in output.splitlines()
        if item.strip()
    ]


def pair_device(device_id):
    return run_tool(
        "idevicepair",
        ["-u", device_id, "pair"],
        timeout=120
    )


def get_device_information(device_id):
    return run_tool(
        "ideviceinfo",
        ["-u", device_id],
        timeout=60
    )


def create_backup(device_id, destination):
    folder = Path(destination)
    folder.mkdir(parents=True, exist_ok=True)

    return run_tool(
        "idevicebackup2",
        [
            "-u", device_id,
            "backup",
            "--full",
            str(folder)
        ],
        timeout=14400
    )


def open_photo_explorer():
    if os.name != "nt":
        raise RuntimeError(
            "Photo Explorer requires Windows."
        )

    subprocess.Popen(
        ["explorer.exe", "shell:MyComputerFolder"]
    )
