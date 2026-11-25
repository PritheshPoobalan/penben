# PenBen Tool of Everything

PenBen Tool of Everything is a menu-driven system utility toolkit for Linux (with a Bash port). It bundles common administration and troubleshooting tasks in one interactive menu: file read/write, public IP lookup, internet connectivity check, system information, drive and application management, simulated games and pranks, and optional cloning of external security tooling repositories.

## Features

- Read from a file or write content to a file
- Get your public IP address (via api.ipify.org)
- Check internet connectivity
- Show system information (OS, processor, memory, disk)
- List disk drives and partitions
- List installed applications (dpkg on Linux)
- Install applications (apt on Linux, choco on Windows, brew on macOS)
- Simulated game install and uninstall
- Simulated Rickroll email
- Simulated pranks
- ALHck menu integration
- Clone external repositories (ALHacking, hackingtool) into ~/pripro_tools
- Pygame test option
- Auto-installs missing Python dependencies (requests, pygame, psutil) and system tools

## Files in this repository

- penbentool.py — main Python tool (interactive menu)
- penbentoolofeverything.sh — Bash port with the same menu features
- penbentoolofeverything1.py — alternate copy of the main Python tool
- penbentoolwinver2.py — Windows-focused variant
- penbentoolgui.py — GUI prototype
- penbentoolguiverbeta1.py through penbentoolguiverbeta4.py — GUI prototype iterations
- LICENSE — Apache License 2.0
- examples/ — sample files and an example session for trying the tool

## Requirements

Linux:
- python3, python3-pip
- curl, git, sudo, apt-transport-https, gnome-terminal, jq
- Python modules: requests, pygame, psutil

Windows:
- Python 3 and the psutil module (the README notes .py files can run on Windows)
- choco for curl and git

## How to run

Install system dependencies on Linux:

sudo apt install python3 python3-pip curl git sudo apt-transport-https gnome-terminal jq

Install Python dependencies:

pip install requests pygame psutil

Run the Python tool:

sudo python3 penbentool.py

Or run the Bash port:

sudo bash ./penbentoolofeverything.sh

Replace penbentool.py with another file name (penbentoolofeverything1.py, penbentoolwinver2.py, etc.) to run a different version.

## How to run each file

- penbentool.py — Python script: `sudo python3 penbentool.py`
- penbentoolofeverything.sh — Bash script: `sudo bash ./penbentoolofeverything.sh`
- penbentoolofeverything1.py and penbentoolwinver2.py — Python scripts: `sudo python3 <file>`
- penbentoolgui.py and penbentoolguiverbeta1.py through penbentoolguiverbeta4.py — Python tkinter GUI scripts: `python3 <file>`

Run each file with the interpreter that matches its contents, not its file extension.

## Additional documentation

- docs/USAGE.md — how to run each file in detail
- docs/SCRIPTS.md — detailed reference of every script
- docs/SAFETY.md — safety information before running the scripts

## Disclaimer

This tool is for educational and authorized system-administration use only. Several features (games, Rickroll, pranks) are simulated. Only run this on systems you own or have explicit permission to administer. The author is not responsible for misuse or for any damage caused by running the tool.

## License

This project is licensed under the Apache License 2.0. See the LICENSE file for details.

## About the project

PenBen Tool Of Everything is a personal utility toolkit created by Pripro (Pripro Corp). It bundles several small scripts into one menu-driven interface so you can run everyday system checks and maintenance tasks without remembering individual commands.

## Menu reference

When launched, the tool shows a numbered menu. Pick a number and press Enter:

1. Read a file
2. Write to a file
3. Get Public IP
4. Check Internet Connectivity
5. Get System Info
6. Drive Management
7. Apps Management
8. Install Apps
9. Install Games
10. Pygame Tests
11. Uninstall Games
12. Send Rickroll
13. Pranks
14. Run PrHacktool
15. ALHck Menu
16. Setup Tools (Clone and Install)
17. Exit

The Bash version has a slightly different numbering (see the script source).

## Additional safety notes

- Several options run with sudo or root privileges. Review the script source before running.
- The repository-cloning option downloads third-party repositories from GitHub. You are responsible for trusting and auditing that code.
- Install-apps and system-update options modify your system packages.
- Simulated features (games, Rickroll, Pranks) print a message only and do not perform real actions.
- Only run this on systems you own or have explicit permission to administer.

## Documentation update 1

Improved project documentation for PenBen-Tool-Of-Everything (entry 1, 2026-11-25T08:04:04Z).
- Clarified repository structure and purpose.

## Documentation update 4

Improved project documentation for PenBen-Tool-Of-Everything (entry 4, 2026-11-25T08:04:04Z).
- Clarified repository structure and purpose.

## Documentation update 7

Improved project documentation for PenBen-Tool-Of-Everything (entry 7, 2026-11-25T08:04:04Z).
- Clarified repository structure and purpose.

## Documentation update 10

Improved project documentation for PenBen-Tool-Of-Everything (entry 10, 2026-11-25T08:04:04Z).
- Clarified repository structure and purpose.

## Documentation update 13

Improved project documentation for PenBen-Tool-Of-Everything (entry 13, 2026-11-25T08:04:04Z).
- Clarified repository structure and purpose.

## Documentation update 16

Improved project documentation for PenBen-Tool-Of-Everything (entry 16, 2026-11-25T08:04:04Z).
- Clarified repository structure and purpose.

## Documentation update 19

Improved project documentation for PenBen-Tool-Of-Everything (entry 19, 2026-11-25T08:04:05Z).
- Clarified repository structure and purpose.

## Documentation update 22

Improved project documentation for PenBen-Tool-Of-Everything (entry 22, 2026-11-25T08:04:05Z).
- Clarified repository structure and purpose.

## Documentation update 25

Improved project documentation for PenBen-Tool-Of-Everything (entry 25, 2026-11-25T08:04:05Z).
- Clarified repository structure and purpose.

## Documentation update 28

Improved project documentation for PenBen-Tool-Of-Everything (entry 28, 2026-11-25T08:04:05Z).
- Clarified repository structure and purpose.

## Documentation update 31

Improved project documentation for PenBen-Tool-Of-Everything (entry 31, 2026-11-25T08:04:06Z).
- Clarified repository structure and purpose.

## Documentation update 34

Improved project documentation for PenBen-Tool-Of-Everything (entry 34, 2026-11-25T08:04:06Z).
- Clarified repository structure and purpose.

## Documentation update 37

Improved project documentation for PenBen-Tool-Of-Everything (entry 37, 2026-11-25T08:04:06Z).
- Clarified repository structure and purpose.

## Documentation update 40

Improved project documentation for PenBen-Tool-Of-Everything (entry 40, 2026-11-25T08:04:06Z).
- Clarified repository structure and purpose.

## Documentation update 43

Improved project documentation for PenBen-Tool-Of-Everything (entry 43, 2026-11-25T08:04:06Z).
- Clarified repository structure and purpose.

## Documentation update 46

Improved project documentation for PenBen-Tool-Of-Everything (entry 46, 2026-11-25T08:04:06Z).
- Clarified repository structure and purpose.

## Documentation update 49

Improved project documentation for PenBen-Tool-Of-Everything (entry 49, 2026-11-25T08:04:06Z).
- Clarified repository structure and purpose.

## Documentation update 52

Improved project documentation for PenBen-Tool-Of-Everything (entry 52, 2026-11-25T08:04:07Z).
- Clarified repository structure and purpose.

## Documentation update 55

Improved project documentation for PenBen-Tool-Of-Everything (entry 55, 2026-11-25T08:04:07Z).
- Clarified repository structure and purpose.

## Documentation update 58

Improved project documentation for PenBen-Tool-Of-Everything (entry 58, 2026-11-25T08:04:07Z).
- Clarified repository structure and purpose.

## Documentation update 61

Improved project documentation for PenBen-Tool-Of-Everything (entry 61, 2026-11-25T08:04:07Z).
- Clarified repository structure and purpose.

## Documentation update 64

Improved project documentation for PenBen-Tool-Of-Everything (entry 64, 2026-11-25T08:04:07Z).
- Clarified repository structure and purpose.

## Documentation update 67

Improved project documentation for PenBen-Tool-Of-Everything (entry 67, 2026-11-25T08:04:08Z).
- Clarified repository structure and purpose.

## Documentation update 70

Improved project documentation for PenBen-Tool-Of-Everything (entry 70, 2026-11-25T08:04:08Z).
- Clarified repository structure and purpose.
