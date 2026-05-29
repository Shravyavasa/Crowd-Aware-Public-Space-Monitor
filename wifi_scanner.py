import subprocess

def count_wifi_devices():
    try:
        # Scans the ARP table for active IP addresses on the local network
        cmd = "arp -a | grep -v 'incomplete' | wc -l"
        count = subprocess.check_output(cmd, shell=True).decode('utf-8').strip()
        return int(count)
    except:
        return 0
