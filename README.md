# PenBen Tool Of Everything

PenBen Tool Of Everything is a collection of system-administration and utility scripts for Linux, with a Windows-oriented variant. It provides menu-driven tools for common tasks such as reading and writing files, checking public IP and internet connectivity, viewing system information, managing drives and installed applications, installing software, downloading games, and cloning or running external security tooling (ALHacking and hackingtool).

The repository includes command-line Python versions, a shell-script version, Tkinter graphical-interface versions, and a Windows variant that requests administrator privileges.

## Project contents

| File | Type | Description |
| --- | --- | --- |
| penbentool.py | Python CLI | Main menu-driven tool for Linux with 17 options |
| penbentoolofeverything1.py | Python CLI | Duplicate copy of penbentool.py |
| penbentoolwinver2.py | Python CLI | Windows variant that elevates to administrator via pyuac |
| penbentoolofeverything.sh | Shell script | Shell version of the tool with a 15-option menu |
| penbentoolgui.py | Python Tkinter GUI | GUI with dependency install, PrHacktool launcher, and game downloader |
| penbentoolguiverbeta1.py | Python Tkinter GUI | GUI beta: alha.sh, PrHacktool, install/uninstall game stubs |
| penbentoolguiverbeta2.py | Python Tkinter GUI | GUI beta: PrHacktool and Alhck menu launcher |
| penbentoolguiverbeta3.py | Python Tkinter GUI | GUI beta: PrHacktool, Alhck, snap/flatpak/apt app listing |
| penbentoolguiverbeta4.py | Python Tkinter GUI | GUI beta: grid-layout variant of beta 3 |
| LICENSE | License | Apache License 2.0 |
| README.md | Documentation | This file |

See docs/SCRIPTS.md for a detailed reference of every script.

## Requirements

Linux:
- Python 3
- pip
- curl, git, sudo, apt-transport-https, gnome-terminal
- Python modules: requests, pygame, psutil

Install on Debian or Ubuntu:

```
sudo apt install python3 python3-pip curl git sudo apt-transport-https gnome-terminal
pip install requests pygame psutil
```

Windows:
- Python 3
- choco (to install curl and git)
- pyuac (for the Windows variant)
- psutil

```
choco install curl git
pip install pyuac psutil
```

## Usage

Run the main Python tool:

```
sudo python3 penbentool.py
```

Run the shell version:

```
sudo bash ./penbentoolofeverything.sh
```

Run a GUI version, for example:

```
python3 penbentoolgui.py
```

Run the Windows variant on Windows:

```
python penbentoolwinver2.py
```

Replace `penbentool.py` with the file version you want to run. See docs/USAGE.md for detailed usage examples.

## Features

The main menu tool offers these options:
1. Read a file
2. Write to a file
3. Get public IP (via api.ipify.org)
4. Check internet connectivity
5. Get system information (OS, processor, memory, disk)
6. Drive management (list disk partitions)
7. Apps management (list installed applications)
8. Install apps (apt on Linux, choco on Windows, brew on macOS)
9. Install games (simulated placeholder)
10. Pygame tests (placeholder)
11. Uninstall games (simulated placeholder)
12. Send Rickroll (simulated placeholder)
13. Pranks (simulated placeholder)
14. Run PrHacktool (launches hackingtool.py if cloned)
15. ALHck menu (runs alhack.sh from the cloned ALHacking repository)
16. Setup tools (clones hackingtool and ALHacking repositories)
17. Exit

GUI versions provide buttons for dependency installation, PrHacktool, Alhck menu, game downloads, and app listings depending on the beta version.

## Documentation

- docs/USAGE.md - step-by-step usage for each script
- docs/SCRIPTS.md - detailed script-by-script reference
- docs/SAFETY.md - safety notes and precautions before running the tool
- docs/CONTRIBUTING.md - how to contribute to this project

## License

This project is licensed under the Apache License 2.0. See the LICENSE file.

## Original usage notes

The following section is the original README content preserved as shipped:

```
How to Run .py and .sh

(.py):sudo python3 penbenXXX.py
XXXX is = to file version deepnding on what version

(.sh):sudo bash ./penbenXXX.sh
XXXX is = to file version deepnding on what version

(.exe):Windows Exutable : Double-Click On the File


(Install Python3) For Linux :
sudo apt install python3 python3-pip
sudo apt install curl git sudo apt-transport-https gnome-terminal
pip install requests pygame psutil


(For Windows) :
choco install curl git


(Note:You can basically run .py on Windows But you must install psutil . Try Searching Chatgpt!")
```
