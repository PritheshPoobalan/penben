# Safety Notes

Read this before running any script in this repository.

## System-level changes

Several scripts run commands with root privileges:
- `sudo apt update`, `sudo apt upgrade -y`, and `sudo apt autoremove -y` update and modify system packages.
- `sudo apt install` installs system packages and user-specified applications.
- `dpkg --get-selections` reads installed package information.

Running these changes your system. Review the code before executing, and consider running the tool in a virtual machine or a disposable environment first.

## External repositories

The setup/clone option downloads and runs third-party repositories:
- https://github.com/Z4nzu/hackingtool.git
- https://github.com/4lbH4cker/ALHacking.git

These repositories are not part of this project. Their authors may change them at any time. The scripts run `alhack.sh` and `hackingtool.py` with `sudo`, which gives them full system access. Inspect the cloned repositories before running them.

## Simulated features

The following features are simulated placeholders only. They print messages or show dialog boxes and do not perform the named action:
- Install games
- Uninstall games
- Send Rickroll (no email is sent)
- Pranks

## Network access

Some functions fetch data from public internet endpoints:
- Public IP: https://api.ipify.org?format=json
- Internet connectivity: https://www.google.com
- Game downloads: user-supplied URLs

Do not enter untrusted URLs in the game downloader. Downloaded archives are extracted to `~/pripropythonscripts/games`; only download archives you trust.

## File access

The read file and write file options access arbitrary paths you type. Writing can overwrite existing files. Double-check paths before confirming.

## Windows variant

`penbentoolwinver2.py` requests administrator privileges through `pyuac`. Some commands it runs (such as `sudo apt`) are Linux-specific and may not work on Windows. Review before use.

## General precautions

- Run with `sudo` only when you understand what the command does.
- Do not run as root on a production machine without reviewing the scripts first.
- Back up important data before using file write or system update features.
- This project is provided under the Apache License 2.0 without warranty.
