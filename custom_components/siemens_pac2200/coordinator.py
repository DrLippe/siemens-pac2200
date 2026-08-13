"""DataUpdateCoordinator for Siemens PAC2200."""
from __future__ import annotations

import asyncio
import inspect
import logging
import struct
from datetime import timedelta
from typing import Any

from homeassistant.core import HomeAssistant
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed

from .const import DOMAIN, SENSOR_DEFINITIONS

_LOGGER = logging.getLogger(__name__)


def _decode_float32(registers: list[int]) -> float:
    """Convert two 16-bit Modbus registers to a float32 value."""
    if len(registers) < 2:
        raise ValueError("Expected two Modbus registers for float32 value")
    raw = struct.pack(">HH", registers[0], registers[1])
    return struct.unpack(">f", raw)[0]


def _device_kwarg(read_method: Any, slave: int) -> dict[str, int]:
    """Return the device keyword supported by the installed pymodbus version."""
    parameters = inspect.signature(read_method).parameters
    if "device_id" in parameters:
        return {"device_id": slave}
    if "slave" in parameters:
        return {"slave": slave}
    if "unit" in parameters:
        return {"unit": slave}
    raise RuntimeError("Unsupported pymodbus read_holding_registers signature")


class PAC2200Coordinator(DataUpdateCoordinator):
    """Poll all PAC2200 registers and cache the decoded values."""

    def __init__(
        self,
        hass: HomeAssistant,
        host: str,
        port: int,
        slave: int,
        delay: int,
        scan_interval: int,
    ) -> None:
        super().__init__(
            hass,
            _LOGGER,
            name=DOMAIN,
            update_interval=timedelta(seconds=scan_interval),
        )
        self._host = host
        self._port = port
        self._slave = slave
        self._delay = delay
        self._client = None
        self._device_kwargs: dict[str, int] | None = None

    async def _get_client(self):
        """Return a connected Modbus client, creating one if needed."""
        from pymodbus import FramerType
        from pymodbus.client import AsyncModbusTcpClient

        if self._client is None or not self._client.connected:
            if self._client is not None:
                self._client.close()

            client = AsyncModbusTcpClient(
                host=self._host,
                port=self._port,
                framer=FramerType.SOCKET,
                timeout=5,
            )
            await client.connect()

            if not client.connected:
                client.close()
                raise ConnectionError(
                    f"Could not connect to PAC2200 at {self._host}:{self._port}"
                )

            self._client = client
            self._device_kwargs = _device_kwarg(
                self._client.read_holding_registers,
                self._slave,
            )

            if self._delay > 0:
                await asyncio.sleep(self._delay)

            _LOGGER.debug(
                "Connected to PAC2200 at %s:%s using %s",
                self._host,
                self._port,
                self._device_kwargs,
            )

        return self._client

    def _reset_client(self) -> None:
        """Close and discard the current Modbus client."""
        if self._client is not None:
            self._client.close()
        self._client = None
        self._device_kwargs = None

    async def async_shutdown(self) -> None:
        """Close the Modbus connection when the integration is unloaded."""
        self._reset_client()

    async def _async_update_data(self) -> dict[str, float | None]:
        """Read all sensor registers."""
        try:
            client = await self._get_client()
        except Exception as exc:
            self._reset_client()
            raise UpdateFailed(f"Connection to PAC2200 failed: {exc}") from exc

        data: dict[str, float | None] = {}
        successful_reads = 0

        for _name, uid, address, *_ in SENSOR_DEFINITIONS:
            try:
                result = await client.read_holding_registers(
                    address=address,
                    count=2,
                    **(self._device_kwargs or {}),
                )
                if result.isError():
                    _LOGGER.warning("Error reading register %s: %s", address, result)
                    data[uid] = None
                    continue

                data[uid] = _decode_float32(result.registers)
                successful_reads += 1
            except Exception as exc:
                _LOGGER.warning("Exception reading register %s: %s", address, exc)
                data[uid] = None
                if not client.connected:
                    self._reset_client()
                    break

        if successful_reads == 0:
            self._reset_client()
            raise UpdateFailed("PAC2200 returned no readable sensor values")

        return data
