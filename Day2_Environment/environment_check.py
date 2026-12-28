# Adobe India Hackathon - Week 1
# Day 2: Environment Setup Verification

import importlib.util
import os
import platform
import shutil
import subprocess
import sys


def command_version(command):
    executable = shutil.which(command)
    if executable is None:
        return False, f"{command} is not available in PATH"

    try:
        result = subprocess.run(
            [command, "--version"],
            capture_output=True,
            text=True,
            timeout=10,
        )
        version_output = (result.stdout or result.stderr).strip().splitlines()
        return result.returncode == 0, version_output[0] if version_output else "Installed"
    except (subprocess.SubprocessError, OSError) as error:
        return False, str(error)


print("ADOBE INDIA HACKATHON")
print("DAY 2: ENVIRONMENT SETUP")
print("-" * 40)

checks = [
    ("Operating System", True, f"{platform.system()} {platform.release()}"),
    ("Python", True, sys.version.split()[0]),
    ("Git", *command_version("git")),
    ("Jupyter", importlib.util.find_spec("jupyter") is not None,
     "Installed" if importlib.util.find_spec("jupyter") is not None
     else "Not installed"),
]

for name, available, detail in checks:
    status = "PASS" if available else "FAIL"
    print(f"{status}: {name} - {detail}")

print("-" * 40)
print("VS Code: Open this project in VS Code and confirm the Python extension.")
print("VS Code executable:", shutil.which("code") or "Not available in PATH")
print("Current directory:", os.getcwd())
