#!/usr/bin/env python3
import socket, requests, dns.resolver

def find_ip(domain):
    ips = set()
    try:
        r = requests.get(f"https://crt.sh/?q=%.{domain}&output=json", timeout=15, verify=False)
        if r.status_code == 200:
            for entry in r.json():
                name = entry.get('name_value', '')
                if name:
                    for sub in name.split('\n'):
                        if sub.strip().lower().endswith(domain):
                            try:
                                ips.add(socket.gethostbyname(sub))
                            except: pass
    except: pass
    return list(ips)

def scan(ip):
    open_ports = []
    for port in [21,22,23,25,53,80,443,3306,3389,8080,8443]:
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(0.5)
            if s.connect_ex((ip, port)) == 0:
                open_ports.append(port)
                print(f"[+] Puerto {port} abierto")
            s.close()
        except: pass
    return open_ports

if __name__ == "__main__":
    target = input("Dominio: ").strip().lower().replace('www.', '')
    print("[1] Buscando IP real...")
    ips = find_ip(target) or [socket.gethostbyname(target)]
    print(f"[+] IP: {ips[0]}")
    print("[2] Escaneando puertos...")
    scan(ips[0])
