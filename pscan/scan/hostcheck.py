## --- hostcheck.py ---

import socket

def host_resolves(host):
    try:
        socket.gethostbyname(host)
        return True
    except socket.gaierror:
        return False
