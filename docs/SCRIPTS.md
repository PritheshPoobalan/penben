# Script Reference

This document describes every script in the repository, what it does, and how it differs from the others.

## penbentool.py

Main command-line tool for Linux. Written in Python 3.

Key behaviors:
- On start, prints a rainbow-colored banner "Pripro Corp (PenBen)" and runs system updates plus dependency installation.
- Defines constants for the tools directory (`~/pripro_tools`), games directory (`~/pripropythonscripts/games`), and the hackingtool and ALHacking repository URLs.
- `install_dependencies` checks and installs `requests`, `pygame`, `psutil`, and apt system packages, then runs `apt update`, `apt upgrade`, and `apt autoremove`.
- `clone_repositories` clones hackingtool and ALHacking into `~/pripro_tools`.
- Menu functions: read file, write file, public IP via api.ipify.org, internet check, system info via `platform` and `psutil`, drive partitions via `psutil.disk_partitions`, installed apps via `dpkg --get-selections`, app install via apt/choco/brew, simulated game install/uninstall, simulated Rickroll, simulated pranks, PrHacktool launcher, ALHck menu launcher, and setup/clone.
- Option 14 runs PrHacktool (`hackingtool.py`) in a new gnome-terminal window with a fallback to the current terminal.
- Exits on option 17.

## penbentoolofeverything1.py

Duplicate copy of `penbentool.py`. Kept as an archived version of the same command-line tool. Behavior is identical to `penbentool.py`.

## penbentoolwinver2.py

Windows-oriented variant of the main command-line tool.

Key differences from `penbentool.py`:
- Calls `pyuac.isUserAdmin()` at import time and elevates with `pyuac.runAsAdmin()` if not running as administrator.
- Menu has 16 options instead of 17.
- Option 10 maps to pranks and option 11 to uninstall games (order differs from the Linux version).
- Option 14 runs PrHacktool; option 15 runs Setup tools (clone repositories); option 16 exits.
- Uses `sudo` in some subprocess calls (harmless on Windows where sudo may not behave the same; review before use on Windows).

## penbentoolofeverything.sh

Shell-script version of the tool.

Key behaviors:
- Runs `sudo apt update && sudo apt upgrade -y` and installs python3-pip, curl, git, and Python modules on start.
- Installs Python dependencies with `pip3 install requests pygame psutil`.
- Menu has 15 options: read file (`cat`), write file, public IP via `curl https://api.ipify.org?format=json` with `jq`, internet check via `curl` against google.com, system info via `uname -a`, `free -h`, `df -h`, `lscpu`, drive listing via `lsblk`, installed apps via `dpkg --get-selections`, app install via `sudo apt install`, simulated game install/uninstall, simulated Rickroll, simulated pranks, repository cloning into ~/pripro_tools, ALHck menu (`~/pripro_tools/ALHacking/alhack.sh`), and exit.
- Depends on `jq` for parsing the public IP JSON response; `jq` is not installed by the script itself.

## penbentoolgui.py

Tkinter graphical-interface version.

Key behaviors:
- Install Dependencies button runs `install_dependencies` and shows a success message box.
- Run PrHacktool button runs `python3 /home/pripro/hackingtool/hackingtool.py` and reports success or error.
- Game Download section takes a game URL and game name, downloads the archive with `requests`, extracts `.zip`, `.tar.gz`, or `.tar` archives into `~/pripropythonscripts/games`, and deletes the archive after extraction. Unsupported formats print an error.
- Window title: "PenBen Tool Of Everything".

## penbentoolguiverbeta1.py

Tkinter GUI beta 1.

Key behaviors:
- Buttons: Run alha.sh Script (`/home/pripro/pripropythonscripts/alha/alha.sh` in gnome-terminal), Run PrHacktool (`/home/pripro/hackingtool/hackingtool.py`), Install Game (placeholder message), Uninstall Game (placeholder message), Exit.
- Window title: "Pripro App", size 300x350.
- Also prints a text menu to the console (options 1-5) but the GUI buttons are the primary interaction.

## penbentoolguiverbeta2.py

Tkinter GUI beta 2.

Key behaviors:
- Buttons: Run PrHacktool, Open Alhck Menu (shows an info message), Exit.
- Window title: "PenBen Tool Of Everything".
- Installs dependencies with `install_dependencies` on startup via `main()`.

## penbentoolguiverbeta3.py

Tkinter GUI beta 3.

Key behaviors:
- Buttons: Run PrHacktool, Open Alhck Menu, List Snap Apps, List Flatpak Apps, List APT Apps, Install Apps, Install Games, Uninstall Games, Exit.
- Most listing and install buttons show an informational message box only (placeholders).
- Window title: "PenBen Tool Of Everything".
- Installs dependencies on startup via `main()`.

## penbentoolguiverbeta4.py

Tkinter GUI beta 4.

Key behaviors:
- Same options as beta 3: PrHacktool, Alhck Menu, List Snap Apps, List Flatpak Apps, List APT Apps, Install Apps, Install Games, Uninstall Games, Exit.
- Uses `grid` layout instead of `pack` for button placement.
- Window title: "PenBen Tool Of Everything".
- Installs dependencies on startup via `main()`.

## Common notes across scripts

- All Python scripts create `~/pripropythonscripts/games` at import time (GAMES_DIR). CLI scripts also create `~/pripro_tools` (TOOLS_DIR).
- Several scripts reference hardcoded paths under `/home/pripro/` for external tools (`hackingtool.py`, `alha.sh`, `alhack.sh`). These only work after the corresponding repositories are cloned to those locations.
- Game install, uninstall, Rickroll, and pranks features are simulated placeholders that print or show messages without performing real actions.
- Most scripts require `sudo` for system-level operations such as `apt update` and `apt install`. Run with care and review the code before executing.
