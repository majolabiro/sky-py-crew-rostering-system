from typing import Dict, List, Optional
from models.flight import Flight
from models.crew import Crew


class Roster:

    #Structure: {crew_id: [Flight, Flight, ...]}

    def __init__(self):
        self.schedule: Dict[str, List[Flight]] = {}

    # metoda nuk ben vetem assign fluturimin, iteron ne liste dhe gjen indeksin ku ora e nisjes se fluturimit te ri eshte me e vogel se e atij ekzistues dhe e ben insert.
    def assign(self, crew_id: str, flight: Flight) -> None:
      
        # Create empty list for crew if this is their first flight
        if crew_id not in self.schedule:
            self.schedule[crew_id] = []

        flights = self.schedule[crew_id]
        insert_idx = 0
        for i, existing_flight in enumerate(flights):
            if flight.departure < existing_flight.departure:
                # Found a flight that departs later, insert before it
                insert_idx = i
                break
            # Otherwise, insert at the end
            insert_idx = i + 1

        flights.insert(insert_idx, flight)


    def get_crew_flights(self, crew_id: str) -> List[Flight]:

        return self.schedule.get(crew_id, [])


    def get_last_flight(self, crew_id: str) -> Optional[Flight]:
        
        flights = self.schedule.get(crew_id, [])
        return flights[-1] if flights else None


    def get_current_location(self, crew_id: str, home_base: str) -> str:

        last_flight = self.get_last_flight(crew_id)
        return last_flight.destination if last_flight else home_base
    

    # Export roster to a dictionary format for JSON serialization.
    def to_dict(self) -> Dict[str, List[str]]:

        return {
            crew_id: [flight.flight_id for flight in flights]
            for crew_id, flights in self.schedule.items()
        }

    # Return a human-readable representation of the roster.
    def __repr__(self) -> str:
        lines = ["Roster:"]
        for crew_id, flights in self.schedule.items():
            flight_ids = [f.flight_id for f in flights]
            lines.append(f"  {crew_id}: {flight_ids}")
        return '\n'.join(lines)
