from datetime import datetime
from typing import Optional


class Flight:

    def __init__(
        self,
        flight_id: str,
        origin: str,
        destination: str,
        departure: str,
        arrival: str,
        aircraft: str
    ):

        self.flight_id = flight_id

        self.origin = origin.upper()
        self.destination = destination.upper()

        # Parse the ISO 8601 timestamp strings into Python datetime objects
        self.departure = self._parse_datetime(departure)
        self.arrival = self._parse_datetime(arrival)

        self.aircraft = aircraft.upper()

        # Validate that arrival is after departure
        self._validate_times()
    
    def _parse_datetime(self, dt_string: str) -> datetime:
        #Parse ISO 8601 timestamp to datetime object.

        if dt_string.endswith('Z'):
            dt_string = dt_string[:-1] + '+00:00'
        return datetime.fromisoformat(dt_string)

    def _validate_times(self) -> None:
        #Ensure arrival time is after departure time.

        if self.arrival <= self.departure:
            raise ValueError(
                f"Flight {self.flight_id}: Arrival time must be after departure time. "
                f"Departure: {self.departure}, Arrival: {self.arrival}"
            )

    @property
    def duration_minutes(self) -> int:

        delta = self.arrival - self.departure
        return int(delta.total_seconds() / 60)
    
    def __repr__(self) -> str:
        return f"Flight({self.flight_id}: {self.origin}->{self.destination})"
