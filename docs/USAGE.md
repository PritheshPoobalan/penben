# Usage Guide

This document explains how to run each script in the PenBen Tool Of Everything repository.

## Prerequisites

On Debian or Ubuntu Linux, install the system tools and Python modules first:

```
sudo apt install python3 python3-pip curl git sudo apt-transport-https gnome-terminal
pip install requests pygame psutil
```

Some menu options require `sudo` because they run `apt update`, `apt upgrade`, `apt install`, or `dpkg --get-selections`.

## Running the main command-line tool

```
sudo python3 penbentool.py
```

What happens on startup:
1. A rainbow-colored intro banner prints "Pripro Corp (PenBen)".
2. The tool runs `install_dependencies`, which checks for `requests`, `pygame`, and `psutil` and installs any missing ones with pip. It also installs `curl`, `git`, `sudo`, and `apt-transport-https` with apt, then runs `apt update`, `apt upgrade`, and `apt autoremove`.
3. A numbered menu appears. Type the number of the option and press Enter.

Menu options:
1. Read a file - enter a path; the file contents print to the terminal.
2. Write to a file - enter a path and content; the content is written to the file.
3. Get public IP - fetches your public IP from https://api.ipify.org?format=json.
4. Check internet connectivity - requests https://www.google.com and reports success or failure.
5. Get system info - prints OS, platform, processor, total memory, and total disk size.
6. Drive management - lists disk partitions with device, mountpoint, and filesystem.
7. Apps management - lists installed applications (`dpkg --get-selections` on Linux, `wmic` on Windows, `brew list` on macOS).
8. Install apps - enter an app name; installs it with apt (Linux), choco (Windows), or brew (macOS).
9. Install games - simulated placeholder; asks for a game name and prints a message.
10. Pygame tests - prints "Running Pygame tests..." (placeholder).
11. Uninstall games - simulated placeholder.
12. Send Rickroll - simulated placeholder; asks for an email address and prints a message. No email is sent.
13. Pranks - simulated placeholder; prints a message only.
14. Run PrHacktool - runs `/home/pripro/hackingtool/hackingtool.py` if the repository has been cloned.
15. ALHck menu - runs `alhack.sh` from the cloned ALHacking repository if present.
16. Setup tools (Clone and Install) - clones https://github.com/Z4nzu/hackingtool.git and https://github.com/4lbH4cker/ALHacking.git into ~/pripro_tools.
17. Exit - quits the program.

Type `17` or select Exit to leave the program. Invalid input prints "Invalid choice! Please try again." and shows the menu again.

## Running the shell script version

```
sudo bash ./penbentoolofeverything.sh
```

The shell script offers a 15-option menu with similar features: read file, write file, public IP, internet check, system info (`uname -a`, `free -h`, `df -h`, `lscpu`), drive listing (`lsblk`), installed applications (`dpkg --get-selections`), app install, simulated game install/uninstall, simulated Rickroll, simulated pranks, repository cloning, ALHack menu, and exit.

## Running GUI versions

Tkinter GUI versions require a graphical desktop. Run one with:

```
python3 penbentoolgui.py
```

Available GUI scripts:
- `penbentoolgui.py` - Install Dependencies button, Run PrHacktool button, and a game download section that accepts a URL and game name and extracts `.zip`, `.tar.gz`, or `.tar` archives into ~/pripropythonscripts/games.
- `penbentoolguiverbeta1.py` - buttons for alha.sh, PrHacktool, install game, uninstall game, and exit.
- `penbentoolguiverbeta2.py` - buttons for PrHacktool, Open Alhck Menu, and exit.
- `penbentoolguiverbeta3.py` - buttons for PrHacktool, Alhck Menu, List Snap Apps, List Flatpak Apps, List APT Apps, Install Apps, Install Games, Uninstall Games, and exit.
- `penbentoolguiverbeta4.py` - same options as beta 3 with a grid button layout.

GUI menu actions such as "List Snap Apps" currently show an informational message box and are placeholders unless noted otherwise.

## Running the Windows variant

```
python penbentoolwinver2.py
```

The Windows variant uses `pyuac` to request administrator privileges if it is not already running as admin. Its menu has 16 options and mirrors the Linux CLI tool, with app installation via choco on Windows.

## Example: read a file

1. Run `sudo python3 penbentool.py`.
2. Choose option 1.
3. Enter a file path, for example `/etc/hostname`.
4. The file contents print under "File content:".
5. Choose option 17 to exit.

## Example: clone the external tool repositories

1. Run `sudo python3 penbentool.py`.
2. Choose option 16 (Setup tools).
3. The script clones hackingtool into ~/pripro_tools/hackingtool and ALHacking into ~/pripro_tools/ALHacking.
4. After cloning, option 14 can run PrHacktool and option 15 can open the ALHck menu.
