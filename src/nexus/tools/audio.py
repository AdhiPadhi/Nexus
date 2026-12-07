from typing import Any, cast
from pycaw.pycaw import AudioUtilities

device = cast(Any, AudioUtilities.GetSpeakers())

def get_volume():
    try:
        device = AudioUtilities.GetSpeakers()
        return {"volume": round(device.volume_percent)}
    except Exception as e:
        raise RuntimeError(f"Failed to get volume: {e}")

def set_volume(level: int):
    try:
        if level < 0 or level > 100:
            raise ValueError("Volume level must be between 0 and 100.")
        device = AudioUtilities.GetSpeakers()
        device.volume_percent = level
        return {"volume": round(device.volume_percent)}
    except Exception as e:
        raise RuntimeError(f"Failed to set volume: {e}")

    
def increase_volumeby(amount: int):
    try:
        device = AudioUtilities.GetSpeakers()
        new_volume = min(device.volume_percent + amount, 100)
        device.volume_percent = new_volume
        return {"volume": round(device.volume_percent)}
    except Exception as e:
        raise RuntimeError(f"Failed to increase volume: {e}")

    
def decrease_volumeby(amount: int):
    try:
        device = AudioUtilities.GetSpeakers()
        new_volume = max(device.volume_percent - amount, 0)
        device.volume_percent = new_volume
        return {"volume": round(device.volume_percent)}
    except Exception as e:
        raise RuntimeError(f"Failed to decrease volume: {e}")

    
def mute_volume():
    try:
        device = AudioUtilities.GetSpeakers()
        volume = device.EndpointVolume
        volume.SetMute(1, None)
        return {"muted": True}
    except Exception as e:
        raise RuntimeError(f"Failed to mute volume: {e}")

    
def unmute_volume():
    try:
        device = AudioUtilities.GetSpeakers()
        volume = device.EndpointVolume
        volume.SetMute(0, None)
        return {"muted": False}
    except Exception as e:
        raise RuntimeError(f"Failed to unmute volume: {e}")
    

