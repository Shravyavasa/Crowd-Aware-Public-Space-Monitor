# Crowd Aware Public Space Monitor

Hybrid crowd detection system using Raspberry Pi — combines Wi-Fi/Bluetooth scanning, IR sensors, and OpenCV-based human detection for real-time public space monitoring.

## Project Info
- **College:** G. Narayanamma Institute of Technology & Science, Hyderabad
- **Branch:** Electronics and Telematics Engineering
- **Year:** 2025-26

## Hardware Required
- Raspberry Pi 4
- Pi Camera Module (connected via CSI)
- 2x IR Sensors (GPIO pins 17 & 27)
- Buzzer (GPIO pin 18)
- 5V Power Supply

## File Structure
```
crowd_detection/
├── main.py            # Main controller & IR sensor logic
├── wifi_scanner.py    # Wi-Fi device counter (ARP table)
├── bt_scanner.py      # Bluetooth device scanner
├── camera_detector.py # OpenCV HOG-based human detection
├── radio_scanner.py   # Probe request packet sniffer
├── requirements.txt   # Python dependencies
└── README.md
```

## Installation
```bash
pip install -r requirements.txt
sudo apt install bluetooth bluez tcpdump
```

## How to Run
```bash
python main.py
```

## How It Works
1. Wi-Fi & Bluetooth modules scan for nearby devices continuously
2. IR sensors at entry/exit track exact people count
3. When device count exceeds threshold, camera activates
4. OpenCV HOG detector identifies and counts humans in frame
5. Buzzer triggers alert if capacity is exceeded

## Configuration (main.py)
| Variable | Default | Description |
|---|---|---|
| MAX_CAPACITY | 5 | Max people allowed |
| WIFI_LIMIT | 10 | Wi-Fi device threshold |
| BT_LIMIT | 2 | Bluetooth device threshold |
| PIN_INLET | 17 | GPIO pin for entry IR sensor |
| PIN_OUTLET | 27 | GPIO pin for exit IR sensor |
| PIN_BUZZER | 18 | GPIO pin for buzzer |
