
import asyncio
import threading

from bleak import BleakClient, BleakScanner

_loop = asyncio.new_event_loop()
threading.Thread(target=_loop.run_forever, daemon=True).start()
_clients = {}


def run(coro):
    return asyncio.run_coroutine_threadsafe(coro, _loop).result()


def get_availablebluetooth(timeout=5):
    try:
        async def scan():
            found = await BleakScanner.discover(timeout=timeout, return_adv=True)
            devices = []
            for address, (device, adv) in found.items():
                name = device.name or adv.local_name
                if name:
                    devices.append({"Bluetooth Name": name, "Address": address, "Signal": adv.rssi})
            return sorted(devices, key=lambda d: d["Signal"], reverse=True)

        return run(scan())
    except Exception as e:
        raise RuntimeError(f"Error scanning Bluetooth devices: {e}")


def disconnect_bluetooth(bluetoothname):
    try:
        async def disconnect():
            client = _clients.pop(bluetoothname.lower(), None)
            if client is None:
                raise RuntimeError("device was not connected by this script")
            await client.disconnect()

        run(disconnect())
        return {"disconnect": True}
    except Exception as e:
        raise RuntimeError(f"Error disconnecting from Bluetooth device '{bluetoothname}': {e}")


def current_bluetooth():
    try:
        from winrt.windows.devices.bluetooth import (
            BluetoothConnectionStatus, BluetoothDevice, BluetoothLEDevice,
        )
        from winrt.windows.devices.enumeration import DeviceInformation

        async def list():
            connected = BluetoothConnectionStatus.CONNECTED
            selectors = [
                BluetoothDevice.get_device_selector_from_connection_status(connected),
                BluetoothLEDevice.get_device_selector_from_connection_status(connected),
            ]
            names = []
            for selector in selectors:
                for info in await DeviceInformation.find_all_async_aqs_filter(selector):
                    if info.name and info.name not in names:
                        names.append(info.name)
            for client in _clients.values():
                if client.is_connected and client.address not in names:
                    names.append(client.address)
            return [{"Bluetooth Name": n} for n in names]

        return run(list())
    except Exception as e:
        raise RuntimeError(f"Error retrieving connected Bluetooth devices: {e}")


def connect_bluetooth(bluetoothname, pair=False, timeout=10):
    try:
        async def connect():
            key = bluetoothname.lower()
            if key in _clients and _clients[key].is_connected:
                return True

            device = await BleakScanner.find_device_by_filter(
                lambda d, adv: (d.name or adv.local_name or "").lower() == key,
                timeout=timeout,
            )
            if device is None:
                raise RuntimeError("device not found nearby")

            client = BleakClient(device)
            await client.connect()
            if pair:
                await client.pair()
            if client.is_connected:
                _clients[key] = client
            return client.is_connected

        return {"connected": run(connect())}
    except Exception as e:
        raise RuntimeError(f"Error connecting to Bluetooth device '{bluetoothname}': {e}")
