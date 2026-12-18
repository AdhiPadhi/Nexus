import screen_brightness_control as sbc
import logging
logging.getLogger("screen_brightness_control.windows").setLevel(logging.ERROR)
def get_brightness():
    try:
        brightness = sbc.get_brightness(display=0)
        return {"brightness": brightness[0]}

    except Exception as e:
        raise RuntimeError(f"Failed to get brightness: {e}")
        
def set_brightness(level: int):
    try:
        sbc.set_brightness(level, display=0)
        return {"brightness": level}
    except Exception as e:
        raise RuntimeError(f"Failed to set brightness: {e}")


def increase_brightnessby(amount: int):
    try:
        current_brightness = sbc.get_brightness(display=0)[0]
        new_brightness = min(current_brightness + amount, 100)
        sbc.set_brightness(new_brightness, display=0)
        return {"brightness": new_brightness}
    except Exception as e:
        raise RuntimeError(f"Failed to increase brightness: {e}")


def decrease_brightnessby(amount: int):
    try:
        current_brightness = sbc.get_brightness(display=0)[0]
        new_brightness = max(current_brightness - amount, 0)
        sbc.set_brightness(new_brightness, display = 0)
        return {"brightness": new_brightness}
    except Exception as e:
        raise RuntimeError(f"Failed to decrease brightness: {e}")
