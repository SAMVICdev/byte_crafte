#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Génère qr.png pour « Ton Master en 90 secondes ».

Usage :
    python make_qr.py                 -> détecte l'IP locale et crée http://IP:8000
    python make_qr.py http://192.168.1.20:8000
    python make_qr.py https://mon-site.fr/jeu

Le QR code pointe vers l'application : un visiteur le scanne avec son
smartphone (même réseau Wi-Fi que le PC du stand) et joue sur mobile.
"""
import sys, socket, os

try:
    import qrcode
except ImportError:
    sys.exit("Lancez d'abord :  pip install qrcode pillow")

def local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))
        return s.getsockname()[0]
    except Exception:
        return "127.0.0.1"
    finally:
        s.close()

if len(sys.argv) > 1:
    url = sys.argv[1]
else:
    ip = local_ip()
    url = f"http://{ip}:8000"
    print(f"[i] IP locale détectée : {ip}")
    print("[i] IMPORTANT : lancez d'abord le serveur avec  python -m http.server 8000")
    print("[i] dans le dossier byte_craft, et vérifiez que le téléphone est sur le même Wi-Fi.")

qr = qrcode.QRCode(box_size=10, border=2)
qr.add_data(url)
qr.make(fit=True)
img = qr.make_image(fill_color="#0b1020", back_color="white")
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "qr.png")
img.save(out)
print(f"[OK] {url}  ->  {os.path.abspath(out)}")
