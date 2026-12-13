## --- pingpong.py ---

import subprocess

from ui.color import Theme
from ui.messages import Text
from scan.tcp import tcpScan
from scan.udp import udpScan
from scan.hostcheck import host_resolves

def ping(host, cflag):

    cmd = ['ping', '-c', '4', host]
    r = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    print(Text.pingpong_warn() + Theme.warn(f"{host}"))
    if r.returncode == 0:
        print(Text.pingpong_host() + Theme.warn(host) + Text.pingpong_valid())
        return portsPrompt(host, cflag)
    if r.returncode != 0:
        while True:
            print(Text.pingpong_error() + Theme.bwhite(f"Host {host}") + Text.pingpong_noreply())
            response = input(Text.pingpong_rscan()).lower()
            if response == "y":
                return portsPrompt(host, cflag)
            elif response == "n":
                print(Text.pingpong_aborting() + Theme.error(f"{host}"))
                return
            else:
                print(Text.pingpong_enter_yn())

def portsPrompt(host, cflag):
    if not host_resolves(host):
        print(Text.tcp_host() + Theme.error(host) + Text.tcp_bad_dns())
        return
    try:
        low = input(Text.pingpong_set_first())
        if low.strip():
            lowPorts = int(low)
        else:
            print(Text.pingpong_set_low())
            lowPorts = 1

        high = input(Text.pingpong_set_last())
        if high.strip():
            highPorts = int(high)
        else:
            print(Text.pingpong_set_high())
            highPorts = 1000

        if not (1 <= lowPorts <= highPorts <= 65535):
            print(Text.pingpong_not_valid())
            lowPorts, highPorts = 1, 1000

    except ValueError:
        print(Text.pingpong_not_valid())
        lowPorts = 1
        highPorts = 1000

    if cflag:
        tcpScan(host, lowPorts, highPorts)
    else:
        udpScan(host, lowPorts, highPorts)
