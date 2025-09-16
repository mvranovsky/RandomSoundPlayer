# Random Sound Player
A simple script which every couple of minutes plays a random noise from directory *sounds/*. Add sounds in format *.mp3* to the directory freely. After every sound, the program waits for a couple of minutes, the default values are from 10 to 100 minutes. The instructions for setup on different operating systems are described below.

## Linux
First, download all the requirements using pip. Alternatively, one can create a python environment before downloading the requirements:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

To run the program in the background, use the line below which utilizes no hang up command which means the program will keep running in the background even if the terminal or the connection to a server is cut

```bash
nohup python3 SoundMaker.py &
```

To specify the low and top limit on the number of minutes between 2 sounds (the exact value is chosen randomly according to a uniform distribution between min. and max. value) use arguments with running the script:

```bash
--min=10
--max=100
```

The default values for minimum and maximum are 10 and 100 minutes. To automatically run the program with every turn on of computer, create a service by creating a file

```bash
sudo nano /etc/systemd/system/random-sound.service
```

and pasting the following text:

```ini
[Unit]
Description=Random Sound Player
After=network.target

[Service]
ExecStart=/usr/bin/python3 /path/to/SoundPlayer.py
WorkingDirectory=/home/username
Restart=always
User=youruser

[Install]
WantedBy=default.target
```

Lastly, enable and restart the service: 

```bash
sudo systemctl daemon-reload
sudo systemctl enable random-sound.service
sudo systemctl start random-sound.service
```

## Windows

First, download all the requirements using `pip`. You can also create a Python virtual environment before installing dependencies:

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```
To run the program in the background, you can use PowerShell:

```powershell
Start-Process python SoundMaker.py
```

This will launch the script and immediately return control to your PowerShell session while the program continues running. One can specify the minimum and maximum number of minutes between two sounds. The program will randomly pick a value from that range using a uniform distribution:

```powershell
python SoundMaker.py --min=10 --max=100
```

If no arguments are given, the default values are 10 minutes (minimum) and 100 minutes (maximum).To run the program on startup, follow the following steps. Press Win + R, type:

```powershell
shell:startup
```

and press Enter.

Place a shortcut to your script (or a *.bat* file that runs it) in this folder.

Example *.bat* file (start_soundmaker.bat):

```powershell
@echo off
cd /d "C:\path\to\project"
call venv\Scripts\activate
python SoundMaker.py
```

This will make the program run automatically whenever you log into Windows.