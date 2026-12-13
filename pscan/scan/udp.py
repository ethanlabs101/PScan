## --- udp.py ---

import socket, time
from ui.color import Theme
from ui.messages import Text
from concurrent.futures import ThreadPoolExecutor, as_completed

def check_udp_port(host, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.settimeout(1)
    try:
        s.connect((host, port))
        s.send(b'\x00' * 16)
        s.recvfrom(1024)
        time.sleep(0.2)
        print(Text.udp_success_port() + Theme.success(port) + Text.udp_open_port())
        return port, "OPEN"
    except ConnectionRefusedError:
        time.sleep(0.2)
        print(Text.udp_error_port() + Theme.error(port) + Text.udp_closed_port())
        return port, "CLOSED"
    except socket.timeout:
        time.sleep(0.2)
        print(Text.udp_warn_port() + Theme.warn(port) + Text.udp_filtered_port())
        return port, "OFILTERED"
    except socket.gaierror:
        time.sleep(0.2)
        print(Text.udp_error_host() + Theme.error(host) + Text.udp_bad_dns())
        return port, "ERROR"
    finally:
        s.close()

def udpScan(host, lowPorts, highPorts):
    results = {}
    with ThreadPoolExecutor(max_workers=10) as ex:
        futures = [ex.submit(check_udp_port, host, port) for port in range(lowPorts, highPorts + 1)]
        for f in as_completed(futures):
            port, state = f.result()
            results[port] = state

    retry = [port for port, state in results.items() if state == "OFILTERED"]
    if retry:
        rep = input(Text.udp_reprobe() + Theme.bwhite(len(retry)) + Text.udp_reprobe_prompt()).strip().lower()
        if rep == "y":
            time.sleep(0.8)
            for port in retry:
                port, state = check_udp_port(host, port)
                results[port] = state
                time.sleep(0.8)
        elif rep == "n":
            print(Text.udp_abort_probe())
        else:
            print(Text.udp_invalid_input())

    states     = list(results.values())
    openp      = states.count("OPEN")
    closed     = states.count("CLOSED")
    ofiltered  = states.count("OFILTERED")
    ports      = highPorts - lowPorts + 1

    print(Text.udp_host() + Theme.warn(host))
    print(Text.udp_success() + Theme.success(openp) + Text.udp_open())
    print(Text.udp_success() + Theme.error(closed) + Text.udp_closed())
    print(Text.udp_success() + Theme.warn(ofiltered) + Text.udp_filtered())
    print(Text.udp_success() + Theme.bwhite(ports) + Text.udp_total())
    print(Text.udp_complete())
    return
