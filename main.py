import time
import RPi.GPIO as GPIO
from wifi_scanner import count_wifi_devices
from bt_scanner import count_bt_devices
from radio_scanner import count_radio_signals
from camera_detector import count_people

# --- CONFIGURATION ---
PIN_INLET = 17
PIN_OUTLET = 27
PIN_BUZZER = 18
MAX_CAPACITY = 5
WIFI_LIMIT, BT_LIMIT = 10, 2

GPIO.setmode(GPIO.BCM)
GPIO.setup(PIN_INLET, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(PIN_OUTLET, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(PIN_BUZZER, GPIO.OUT)

room_count = 0
sequence = []

def buzzer_beep(duration=0.1):
    GPIO.output(PIN_BUZZER, GPIO.HIGH)
    time.sleep(duration)
    GPIO.output(PIN_BUZZER, GPIO.LOW)

def ir_callback(channel):
    global room_count, sequence
    sensor = "IN" if channel == PIN_INLET else "OUT"
    if not sequence or sequence[-1] != sensor:
        sequence.append(sensor)

    if sequence == ["IN", "OUT"]:
        room_count += 1
        buzzer_beep(0.1)
        print(f"\n[EVENT] Entry Detected! Total: {room_count}")
        sequence = []
    elif sequence == ["OUT", "IN"]:
        room_count = max(0, room_count - 1)
        buzzer_beep(0.2)
        print(f"\n[EVENT] Exit Detected! Total: {room_count}")
        sequence = []
    if len(sequence) > 2:
        sequence = []

# Attach Interrupts
GPIO.add_event_detect(PIN_INLET, GPIO.FALLING, callback=ir_callback, bouncetime=300)
GPIO.add_event_detect(PIN_OUTLET, GPIO.FALLING, callback=ir_callback, bouncetime=300)

def main():
    print("\n--- HYBRID SYSTEM ONLINE ---")
    try:
        while True:
            w = count_wifi_devices()
            b = count_bt_devices()

            print(f"[STATUS] IR_Room: {room_count} | WiFi: {w} | BT: {b}")

            # Trigger Camera and Capacity Alarms
            if room_count >= MAX_CAPACITY:
                print("!!! OVER CAPACITY !!!")
                buzzer_beep(0.5)

            if room_count > 0 or b > 0 or w > WIFI_LIMIT:
                print(">>> STARTING AI VISION VERIFICATION...")
                p = count_people()
                print(f"*** AI COUNT: {p} ***")

            time.sleep(2)
    except KeyboardInterrupt:
        print("\nShutting down...")
    finally:
        GPIO.cleanup()

if __name__ == "__main__":
    main()
