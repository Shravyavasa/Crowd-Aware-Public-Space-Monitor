import subprocess

def count_radio_signals():
    try:
        cmd = "sudo tcpdump -l -i wlan0 -n type mgt subtype probe-req -c 10 -t 2>/dev/null | wc -l"
        res = subprocess.check_output(cmd, shell=True).decode('utf-8').strip()
        return int(res) if res else 0
    except:
        return 0
