# Usage Examples

Run the main command-line tool:

sudo python3 penbentool.py

Run the shell script version:

sudo bash ./penbentoolofeverything.sh

Run a GUI version (requires a graphical desktop):

python3 penbentoolgui.py

Run the Windows variant (Windows only):

python penbentoolwinver2.py

Read a file with the main tool:

1. Run sudo python3 penbentool.py
2. Choose option 1 (Read a file)
3. Enter a file path, for example /etc/hostname
4. The file contents print under "File content:"
5. Choose option 17 to exit

Clone the external tool repositories:

1. Run sudo python3 penbentool.py
2. Choose option 16 (Setup tools)
3. The script clones hackingtool into ~/pripro_tools/hackingtool and ALHacking into ~/pripro_tools/ALHacking
4. After cloning, choose option 14 to run PrHacktool or option 15 for the ALHck menu

Install dependencies on Debian or Ubuntu:

sudo apt install python3 python3-pip curl git sudo apt-transport-https gnome-terminal
pip install requests pygame psutil
