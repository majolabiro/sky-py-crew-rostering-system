from typing import List, Dict, Tuple
from models.flight import Flight
from models.crew import Crew
from roster import Roster
from validator import RosterValidator

class Scheduler:

    def __init__(self, crew_list: List[Crew]):
        self.crew_list = crew_list
        self.crew_dict = {c.crew_id: c for c in crew_list}
        self.validator = RosterValidator(self.crew_dict)

    def schedule_flights(self, flights: List[Flight]) -> Tuple[Roster, List[Flight]]:

        roster = Roster()
        unassigned: List[Flight] = []
        sorted_flights = sorted(flights, key=lambda f: f.departure)

        for flight in sorted_flights:
            assigned = False

            for crew in self.crew_list:

                can_assign, reason = self.validator.can_assign(crew, flight, roster)
 
                if can_assign:

                    roster.assign(crew.crew_id, flight)
                    assigned = True
                    print(f"Assigned {flight.flight_id} to {crew.crew_id}")
                    break  
                else:
                    print(f"  Cannot assign {flight.flight_id} to {crew.crew_id}: {reason}")

            if not assigned:
                unassigned.append(flight)
                print(f"UNASSIGNED: {flight.flight_id} ({flight.origin}->{flight.destination})")

        return roster, unassigned

    def validate_final_roster(self, roster: Roster) -> bool:

        #check final i te gjithe planit perfundimtar 
        is_valid, errors = self.validator.validate_roster(roster)

        if not is_valid:
            print("\nRoster Validation Errors:")
            for error in errors:
                print(f"  - {error}")
        else:
            print("\nRoster validation passed!")

        return is_valid
