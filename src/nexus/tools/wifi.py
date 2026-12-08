
import time
import pywifi

import subprocess, tempfile, os
from xml.sax.saxutils import escape

def parser(output):
    networks = []
    lines = output.splitlines()
    current_network = {}
    
    for line in lines:
        line = line.strip()
        if line.startswith("SSID"):
            if current_network:
                networks.append(current_network)
                current_network = {}
            current_network["SSID"] = line.split(":",1)[1].strip()
    
    if current_network:
        networks.append(current_network)
    
    return networks


def scan_wifi():

    try:
        iface = pywifi.PyWiFi().interfaces()[0]
        iface.scan()
        time.sleep(5)
        result = subprocess.run(["netsh", "wlan", "show", "networks"], capture_output=True, text=True)
        if result.returncode != 0:
            raise RuntimeError(f"Error scanning Wi-Fi networks: {result.stderr}")
        
        return parser(result.stdout)
    except Exception as e:
        raise RuntimeError(f"Error scanning Wi-Fi networks: {e}")
    

def disconnect_wifi():
    try:
     
        result =subprocess.run(["netsh", "wlan", "disconnect"], capture_output=True, text=True)
        if result.returncode != 0:
            raise RuntimeError(f"Error disconnecting from Wi-Fi network: {result.stderr}")
        else:
            return { "disconnect": True }
    except Exception as e:
        raise RuntimeError(f"Error disconnecting from Wi-Fi network: {e}")



def current_wifi():
    try:
        result = subprocess.run(["netsh", "wlan", "show", "interfaces"], capture_output=True, text=True)
        if result.returncode != 0:
            raise RuntimeError(f"Error retrieving current Wi-Fi network: {result.stderr}")
        
        lines = result.stdout.splitlines()
        for line in lines:
            if "SSID" in line and "BSSID" not in line:
                ssid = line.split(":", 1)[1].strip()
                return {"Wifi Name": ssid}
        
        return {"Wifi Name": None}
    except Exception as e:
        raise RuntimeError(f"Error retrieving current Wi-Fi network: {e}")



def connect_wifi(ssid, password=None):
    path = None
    try:
      
        if password:
            profile = f"""<?xml version="1.0"?>
<WLANProfile xmlns="http://www.microsoft.com/networking/WLAN/profile/v1">
    <name>{escape(ssid)}</name>
    <SSIDConfig><SSID><name>{escape(ssid)}</name></SSID></SSIDConfig>
    <connectionType>ESS</connectionType>
    <connectionMode>auto</connectionMode>
    <MSM><security>
        <authEncryption>
            <authentication>WPA2PSK</authentication>
            <encryption>AES</encryption>
            <useOneX>false</useOneX>
        </authEncryption>
        <sharedKey>
            <keyType>passPhrase</keyType>
            <protected>false</protected>
            <keyMaterial>{escape(password)}</keyMaterial>
        </sharedKey>
    </security></MSM>
</WLANProfile>"""
            with tempfile.NamedTemporaryFile("w", suffix=".xml", delete=False, encoding="utf-8") as f:
                f.write(profile)
                path = f.name

            result = subprocess.run(["netsh", "wlan", "add", "profile", f"filename={path}"], capture_output=True, text=True)
            if result.returncode != 0:
                raise RuntimeError(result.stdout or result.stderr)

        result = subprocess.run(["netsh", "wlan", "connect", f"name={ssid}"],capture_output=True, text=True)
        if result.returncode != 0:
            raise RuntimeError(result.stdout or result.stderr)

        time.sleep(5)
        connected = current_wifi()["Wifi Name"] == ssid
        if not connected and password:
        
            subprocess.run(["netsh", "wlan", "delete", "profile", f"name={ssid}"], capture_output=True, text=True)
        return {"connected": connected}
    except Exception as e:
        raise RuntimeError(f"Error connecting to Wi-Fi network '{ssid}': {e}")
    finally:
        if path and os.path.exists(path):
            os.remove(path) 


import ctypes, sys

if not ctypes.windll.shell32.IsUserAnAdmin():
    ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, " ".join(f'"{a}"' for a in sys.argv), None, 1)
    sys.exit()


subprocess.run(["netsh", "interface", "set", "interface", "Wi-Fi", "disabled"])   # off

print(connect_wifi("Abhinav's S25","82211456"))