PenBen Tool Of Everything
=========================

PenBen Tool Of Everything is a menu-driven system utility toolkit for Linux
and Windows. It provides common system administration and maintenance tasks
in a single program: read and write files, check your public IP address,
test internet connectivity, view system information, list disk drives and
installed applications, install applications, and clone third-party security
tool repositories.

The repository contains a Python command-line version, a Bash shell version,
and Tkinter-based graphical versions (including beta builds and a Windows
build). All versions share the same core features.

Features
--------
- Read the contents of a file
- Write content to a file
- Fetch your public IP address
- Check internet connectivity
- Display system information (OS, platform, processor, memory, disk)
- List available disk drives and partitions
- List installed applications
- Install applications (apt on Linux, choco on Windows, brew on macOS)
- Install and uninstall games (simulated placeholders)
- Send a Rickroll email (simulated placeholder)
- Pranks (simulated placeholder)
- Run the PrHacktool menu (Python versions)
- Run the ALHack menu (cloned from github.com/4lbH4cker/ALHacking)
- Clone the hackingtool and ALHacking repositories
- Exit the program

Requirements
------------
Linux:
- Python 3
- pip
- Python modules: requests, pygame, psutil
- System tools: curl, git, sudo, apt-transport-https, gnome-terminal
- Root or sudo access for system updates and package installation

Windows:
- Python 3
- Python modules: requests, pygame, psutil, pyuac (Windows build)
- curl and git (install with: choco install curl git)

Installation
------------
Linux:
    sudo apt install python3 python3-pip
    sudo apt install curl git sudo apt-transport-https gnome-terminal
    pip install requests pygame psutil

Windows:
    choco install curl git
    pip install requests pygame psutil pyuac

Usage
-----
Clone this repository:
    git clone https://github.com/PritheshPoobalan/PenBen-Tool-Of-Everything.git
    cd PenBen-Tool-Of-Everything

Python CLI version (Linux):
    sudo python3 penbentool.py

Python GUI version (Linux):
    sudo python3 penbentoolgui.py

Shell version (Linux):
    sudo bash ./penbentoolofeverything.sh

Windows:
    Run the Windows build (penbentoolwinver2.py) with Python 3, or double-click
    the compiled .exe.

Each version opens a numbered menu. Type the number of the option you want
and press Enter. Choose the exit option to quit.

See docs/USAGE.md for detailed usage examples and docs/FILES.md for a
description of every file in this repository.

Menu options (Python CLI version)
---------------------------------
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

Safety notice
-------------
Several features run commands with sudo or root privileges, modify system
packages, clone external repositories, and write files to paths you provide.
Review the source code before running the tool, and only run it on systems
you own or are authorized to administer.

License
-------
This project is licensed under the terms found in LICENSE.

Original README content (preserved)
-----------------------------------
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


(Note:You can basically run .py on Windows But you must install psutil . Try Searching Chatgpt!)
