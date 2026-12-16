import time
import pywifi
import subprocess
import tempfile
import os
from xml.sax.saxutils import escape


def parser(output):
    networks = []

    for line in output.splitlines():
        line = line.strip()

        if line.startswith("SSID"):
            networks.append(line.split(":", 1)[1].strip())

    return networks


def get_availablenetworks():
    try:
        iface = pywifi.PyWiFi().interfaces()[0]
        iface.scan()
        time.sleep(5)

        result = subprocess.run(
            ["netsh", "wlan", "show", "networks"],
            capture_output=True,
            text=True
        )

        if result.returncode != 0:
            raise RuntimeError(result.stderr)

        return {"networks": parser(result.stdout)}

    except Exception as e:
        raise RuntimeError(f"Error scanning Wi-Fi networks: {e}")


def disconnect_wifi():
    try:
        result = subprocess.run(
            ["netsh", "wlan", "disconnect"],
            capture_output=True,
            text=True
        )

        if result.returncode != 0:
            raise RuntimeError(result.stderr)

        return {"disconnected": True}

    except Exception as e:
        raise RuntimeError(f"Error disconnecting from Wi-Fi network: {e}")


def current_wifi():
    try:
        result = subprocess.run(
            ["netsh", "wlan", "show", "interfaces"],
            capture_output=True,
            text=True
        )

        if result.returncode != 0:
            raise RuntimeError(result.stderr)

        for line in result.stdout.splitlines():
            if "SSID" in line and "BSSID" not in line:
                ssid = line.split(":", 1)[1].strip()
                return {"ssid": ssid}

        return {"ssid": None}

    except Exception as e:
        raise RuntimeError(f"Error retrieving current Wi-Fi network: {e}")


def connect_wifi(wifiname: str, password: str | None = None):
    path = None

    try:
        if password:
            profile = f"""<?xml version="1.0"?>
<WLANProfile xmlns="http://www.microsoft.com/networking/WLAN/profile/v1">
    <name>{escape(wifiname)}</name>
    <SSIDConfig><SSID><name>{escape(wifiname)}</name></SSID></SSIDConfig>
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

            with tempfile.NamedTemporaryFile(
                "w", suffix=".xml", delete=False, encoding="utf-8"
            ) as f:
                f.write(profile)
                path = f.name

            result = subprocess.run(
                ["netsh", "wlan", "add", "profile", f"filename={path}"],
                capture_output=True,
                text=True
            )

            if result.returncode != 0:
                raise RuntimeError(result.stdout or result.stderr)

        result = subprocess.run(
            ["netsh", "wlan", "connect", f"name={wifiname}"],
            capture_output=True,
            text=True
        )

        if result.returncode != 0:
            raise RuntimeError(result.stdout or result.stderr)

        time.sleep(5)

        ssid = current_wifi()["ssid"]

        return {
            "connected": ssid == wifiname,
            "ssid": ssid
        }

    except Exception as e:
        raise RuntimeError(
            f"Error connecting to Wi-Fi network '{wifiname}': {e}"
        )

    finally:
        if path and os.path.exists(path):
            os.remove(path)