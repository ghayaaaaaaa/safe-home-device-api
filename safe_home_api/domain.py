"""In-memory device state and a deliberately small command allowlist."""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from threading import RLock


class DeviceCommand(str, Enum):
    TURN_ON = "turn_on"
    TURN_OFF = "turn_off"
    STATUS = "status"


class DeviceNotFound(LookupError):
    """Raised when a request names a device outside the local demo registry."""


@dataclass
class Device:
    device_id: str
    name: str
    room: str
    state: str = "off"

    def as_public_dict(self) -> dict[str, str]:
        return {
            "id": self.device_id,
            "name": self.name,
            "room": self.room,
            "state": self.state,
        }


class DeviceController:
    """Manage fictional devices without passing commands to real hardware."""

    def __init__(self) -> None:
        self._devices = {
            "kitchen-light": Device("kitchen-light", "Kitchen light", "Kitchen"),
            "living-room-light": Device(
                "living-room-light", "Living room light", "Living room"
            ),
        }
        self._lock = RLock()

    def list_devices(self) -> list[dict[str, str]]:
        with self._lock:
            return [device.as_public_dict() for device in self._devices.values()]

    def get_device(self, device_id: str) -> dict[str, str]:
        with self._lock:
            device = self._devices.get(device_id)
            if device is None:
                raise DeviceNotFound(device_id)
            return device.as_public_dict()

    def execute(self, device_id: str, command: DeviceCommand) -> dict[str, str]:
        with self._lock:
            device = self._devices.get(device_id)
            if device is None:
                raise DeviceNotFound(device_id)

            if command is DeviceCommand.TURN_ON:
                device.state = "on"
            elif command is DeviceCommand.TURN_OFF:
                device.state = "off"

            return device.as_public_dict()
