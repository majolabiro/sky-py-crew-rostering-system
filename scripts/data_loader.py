import csv
from typing import List
from pathlib import Path
from models.flight import Flight
from models.crew import Crew

#open and read csv using DictReader
#reads each row and creates a flight object


def load_flights(filepath: str) -> List[Flight]:

    flights = []

    with open(filepath, 'r', newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                flight = Flight(
                    flight_id=row['flight_id'],
                    origin=row['origin'],
                    destination=row['destination'],
                    departure=row['departure'],
                    arrival=row['arrival'],
                    aircraft=row['aircraft']
                )
                flights.append(flight)
            except ValueError as e:
                print(f"Warning: Skipping invalid flight - {e}")

    return flights

def load_crew(filepath: str) -> List[Crew]:
 
    crew_list = []

    with open(filepath, 'r', newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            crew = Crew(
                crew_id=row['crew_id'],
                home_base=row['home_base'],
                qualifications=row['qualifications']
            )
            crew_list.append(crew)

    return crew_list
