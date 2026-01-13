from typing import Dict, List, Tuple, Optional
from models.flight import Flight
from models.crew import Crew
from roster import Roster


class ValidationError(Exception):
    pass

#Klasa pergjegjese per integritetin e te dhenave dhe sigurine e operacioneve
#Garanton qe asnje rregull nuk shkelet gjate planifikimit

class RosterValidator:

    MINIMUM_REST_MINUTES = 60

    def __init__(self, crew_dict: Dict[str, Crew]):
        self.crew_dict = crew_dict
        #Metoda __init__ inicializon Validator-in me një dict të ekuipazhit, per te patur akses direkt ne kualifikimet e cdo anetari

    def validate_roster(self, roster: Roster) -> Tuple[bool, List[str]]:
        
        errors = []
 
        for crew_id, flights in roster.schedule.items():
           
           # per cdo crew id, merr objektin e plote te tij ne crew_dict
            crew = self.crew_dict.get(crew_id)
            if not crew:
                errors.append(f"Unknown crew member: {crew_id}")
                continue

            #index i, per krahasimin e fluturimin aktual me atë paraardhës.
            for i, flight in enumerate(flights):

                qual_error = self._check_qualification(crew, flight)
                if qual_error:
                    errors.append(qual_error)

                if i > 0:
                    prev_flight = flights[i - 1]

                    loc_error = self._check_location_continuity(crew, prev_flight, flight)
                    if loc_error:
                        errors.append(loc_error)

                    rest_error = self._check_minimum_rest(crew, prev_flight, flight)
                    if rest_error:
                        errors.append(rest_error)

        #validimi nese ska errore
        return (len(errors) == 0, errors)
    
    def _check_qualification(self, crew: Crew, flight: Flight) -> Optional[str]:

        if not crew.is_qualified_for(flight.aircraft):
            return (
                f"Qualification Error for Crew {crew.crew_id}: "
                f"Not qualified for aircraft {flight.aircraft} on flight {flight.flight_id}"
            )
        return None

    def _check_location_continuity(self, crew: Crew, prev_flight: Flight, current_flight: Flight) -> Optional[str]:
      
        if prev_flight.destination != current_flight.origin:
            return (
                f"Illegal Connection for Crew {crew.crew_id}: "
                f"{prev_flight.destination} does not match {current_flight.origin} "
                f"(flights {prev_flight.flight_id} -> {current_flight.flight_id})"
            )
        return None

    def _check_minimum_rest(self, crew: Crew, prev_flight: Flight, current_flight: Flight) -> Optional[str]:

        rest_time = (current_flight.departure - prev_flight.arrival).total_seconds() / 60

        if rest_time < self.MINIMUM_REST_MINUTES:
            return (
                f"Insufficient Rest for Crew {crew.crew_id}: "
                f"Only {int(rest_time)} minutes between flights "
                f"{prev_flight.flight_id} and {current_flight.flight_id} "
                f"(minimum {self.MINIMUM_REST_MINUTES} required)"
            )
        return None

    
    def can_assign(self, crew: Crew, flight: Flight, roster: Roster) -> Tuple[bool, Optional[str]]:
        
        if not crew.is_qualified_for(flight.aircraft):
            return (False, f"Not qualified for {flight.aircraft}")

        last_flight = roster.get_last_flight(crew.crew_id)

        #nese nuk ka asnje fluturim te caktuar, verfiko nese pika e nisjes = aeroportin baze te crew
        if last_flight is None:
            if crew.home_base != flight.origin:
                return (False, f"Crew at {crew.home_base}, flight departs from {flight.origin}")
            return (True, None)

        #nese ka fluturim te caktuar, verifiko qe piloti po niset nga i njejti aeroport ku u ul heren e fundit.
        if last_flight.destination != flight.origin:
            return (
                False,
                f"Crew at {last_flight.destination}, flight departs from {flight.origin}"
            )

        #minimumi i rest midis fluturimeve 60 min
        rest_time = (flight.departure - last_flight.arrival).total_seconds() / 60
        if rest_time < self.MINIMUM_REST_MINUTES:
            return (False, f"Only {int(rest_time)} minutes rest (need {self.MINIMUM_REST_MINUTES})")

        #nese kalojne gjithe validimet
        return (True, None)
