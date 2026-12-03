import screen_brightness_control as sbc

brightness = sbc.get_brightness(0)
print(f"Current brightness: {brightness}%")
print(type(brightness))
sbc.fade_brightness(70)


def get_brightness():
    try:
        brightness = sbc.get_brightness(display=0)
        return {"brightness": brightness[0]}

    except Exception as e:
        raise RuntimeError(f"Failed to get brightness: {e}")

def set_brightness(level: int):
    try:
        sbc.set_brightness(level)
        return {"message": f"Brightness set to {level}%"}
    except Exception as e:
        raise RuntimeError(f"Failed to set brightness: {e}")


def increase_brightnessby(amount: int):
    try:
        current_brightness = sbc.get_brightness(display=0)[0]
        new_brightness = min(current_brightness + amount, 100)
        sbc.set_brightness(new_brightness)
        return {"message": f"Brightness increased to {new_brightness}%"}
    except Exception as e:
        raise RuntimeError(f"Failed to increase brightness: {e}")


def decrease_brightnessby(amount: int):
    try:
        current_brightness = sbc.get_brightness(display=0)[0]
        new_brightness = max(current_brightness - amount, 0)
        sbc.set_brightness(new_brightness)
        return {"message": f"Brightness decreased to {new_brightness}%"}
    except Exception as e:
        raise RuntimeError(f"Failed to decrease brightness: {e}")