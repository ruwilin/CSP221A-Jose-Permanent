"""
ASTRO-99 - Starship Command System
A small object-oriented simulation of an interstellar fleet.
"""

from __future__ import annotations

import abc
import functools
import logging

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")


class InsufficientFuelError(Exception):
    """Raised when a starship doesn't have enough fuel to execute a mission."""

    def __init__(self, callsign: str, required: float, available: float):
        self.callsign = callsign
        self.required = required
        self.available = available
        message = (
            f"Vessel '{callsign}' requires {required}% fuel for this jump "
            f"but currently only has {available}% in the reserves."
        )
        super().__init__(message)


class Starship(abc.ABC):
    """Abstract base class for all vessels in the fleet."""

    faction = "Galactic Alliance"
    active_vessels = 0

    def __init__(self, callsign: str, fuel: int = 100):
        self.callsign = callsign
        self._fuel = 0
        self.fuel = fuel  # Routes through the clamped property setter
        Starship.active_vessels += 1

    @property
    def fuel(self) -> int:
        return self._fuel

    @fuel.setter
    def fuel(self, value: int) -> None:
        self._fuel = max(0, min(100, value))

    def burn_fuel(self, amount: float) -> None:
        """Shared fuel-consumption logic used by every subclass's execute_mission()."""
        if amount > self.fuel:
            raise InsufficientFuelError(self.callsign, amount, self.fuel)
        self.fuel -= amount

    @classmethod
    def from_manifest(cls, manifest_data: dict) -> "Starship":
        """Alternative constructor: commission a starship instance from a dictionary."""
        return cls(**manifest_data)

    @abc.abstractmethod
    def execute_mission(self, **kwargs):
        """Every subclass must define its own specific mission parameters."""
        raise NotImplementedError

    def __str__(self) -> str:
        return f"Ship: {self.callsign} [Fuel: {self.fuel}%]"

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(callsign={self.callsign!r}, fuel={self.fuel!r})"


def track_telemetry(func):
    """Decorator that logs the initiation and completion of a ship's systems, preserving identity."""

    @functools.wraps(func)
    def wrapper(self, *args, **kwargs):
        logging.info(f"[COMMS] {self.callsign}: Initiating {func.__name__} protocol...")
        result = func(self, *args, **kwargs)
        logging.info(f"[COMMS] {self.callsign}: {func.__name__} protocol completed successfully.")
        return result

    return wrapper


class Freighter(Starship):
    """A heavy transport vessel designed for moving cargo."""

    def __init__(self, callsign: str, fuel: int = 100, cargo_tonnage: int = 5000):
        super().__init__(callsign, fuel)
        self.cargo_tonnage = cargo_tonnage

    @track_telemetry
    def execute_mission(self, **kwargs):
        """Perform a supply run, consuming fuel reserves."""
        self.burn_fuel(15)
        return f"Freighter {self.callsign} delivered {self.cargo_tonnage} tons of supplies to the outer colony."


class ScoutVessel(Starship):
    """A nimble ship deployed for deep-space reconnaissance."""

    def __init__(self, callsign: str, fuel: int = 100, sensor_range: int = 300):
        super().__init__(callsign, fuel)
        self.sensor_range = sensor_range

    def execute_mission(self, **kwargs):
        """Conduct a sector scan, consuming fuel reserves."""
        self.burn_fuel(25)
        return f"Scout {self.callsign} mapped the sector with a sensor radius of {self.sensor_range} light-minutes."
