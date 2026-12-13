## --- tcp.py ---

import socket
from ui.color import Theme
from ui.messages import Text
from concurrent.futures import ThreadPoolExecutor, as_completed

def check_tcp_port(host, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)
    try:
        result = s.connect_ex((host, port))
    except socket.gaierror:
        return
    finally:
        s.close()
    if result == 0:
        print(Text.tcp_port() + Theme.bwhite(port) + Text.tcp_open_port())
        return port
    return None

def tcpScan(host, lowPorts, highPorts):
    open_ports = []
    with ThreadPoolExecutor(max_workers=100) as ex:
        futures = [ex.submit(check_tcp_port, host, port) for port in range(lowPorts, highPorts + 1)]
        ports = highPorts - lowPorts + 1

        for f in as_completed(futures):
            result = f.result()
            if result is not None:
                open_ports.append(result)

    print(Text.tcp_open_report() + Theme.success(len(open_ports)) + Text.tcp_closed_report() + Theme.error(ports - len(open_ports)) + Text.tcp_total_report() + Theme.warn(ports))
    print(Text.tcp_complete())
    return
