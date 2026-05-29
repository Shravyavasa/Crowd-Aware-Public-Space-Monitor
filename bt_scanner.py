import subprocess
import time
import os

def count_bt_devices():
    try:
        # Start a background scan to find new signals
        subprocess.Popen(['bluetoothctl', 'scan', 'on'], stdout=subprocess.PIPE, stderr=subprocess.PIPE)

        # Wait 10 seconds to capture modern smartphone signals
        time.sleep(10)

        # Pull the list of all currently visible devices
        out = subprocess.check_output(['bluetoothctl', 'devices']).decode('utf-8')

        # Stop scanning to free up the 2.4GHz antenna for WiFi
        os.system("sudo bluetoothctl scan off > /dev/null 2>&1")

        count = len([l for l in out.split('\n') if 'Device' in l])
        return count
    except:
        return 0
