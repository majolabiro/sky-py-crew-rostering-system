import unittest
from datetime import datetime
from models.flight import Flight
from models.crew import Crew
from roster import Roster
from validator import RosterValidator

#Unit tests for the SkyPy Crew Rostering System.

class TestFlightModel(unittest.TestCase):
    
    #Test flight duration calculation.
    def test_flight_duration(self):
        flight = Flight(
            flight_id="FL001",
            origin="JFK",
            destination="LHR",
            departure="2024-02-01T08:00:00Z",
            arrival="2024-02-01T15:00:00Z",
            aircraft="B747"
        )
        self.assertEqual(flight.duration_minutes, 420)  # 7 hours = 420 minutes
    
    #Test that arrival before departure raises an error.
    def test_invalid_times_raises_error(self):
        with self.assertRaises(ValueError):
            Flight(
                flight_id="FL_BAD",
                origin="JFK",
                destination="LHR",
                departure="2024-02-01T15:00:00Z",
                arrival="2024-02-01T08:00:00Z",  # Before departure!
                aircraft="B747"
            )

# Tests for the Crew class
class TestCrewModel(unittest.TestCase):
    
    #Test aircraft qualification checking.
    def test_qualification_check(self):
        crew = Crew(
            crew_id="C001",
            home_base="JFK",
            qualifications="B747;A320"
        )
        self.assertTrue(crew.is_qualified_for("B747"))
        self.assertTrue(crew.is_qualified_for("A320"))
        self.assertFalse(crew.is_qualified_for("B777"))

# Tests for valid and invalid flight connections
class TestValidConnections(unittest.TestCase):
    
    #Set up test fixtures.
    def setUp(self):
        self.crew = Crew(
            crew_id="C001",
            home_base="JFK",
            qualifications="B747;A320"
        )
        self.crew_dict = {"C001": self.crew}
        self.validator = RosterValidator(self.crew_dict)
    
    # Test a valid connection: JFK->LHR, LHR->CDG.
    def test_valid_connection(self):
        flight1 = Flight(
            flight_id="FL001",
            origin="JFK",
            destination="LHR",
            departure="2024-02-01T08:00:00Z",
            arrival="2024-02-01T15:00:00Z",
            aircraft="B747"
        )
        flight2 = Flight(
            flight_id="FL002",
            origin="LHR",
            destination="CDG",
            departure="2024-02-01T17:00:00Z",  # 2 hours after arrival
            arrival="2024-02-01T18:30:00Z",
            aircraft="A320"
        )
        
        roster = Roster()
        roster.assign("C001", flight1)
        roster.assign("C001", flight2)
        
        is_valid, errors = self.validator.validate_roster(roster)
        self.assertTrue(is_valid, f"Expected valid roster, got errors: {errors}")
    
    # Test an invalid location connection: JFK->LHR, JFK->CDG 
    def test_invalid_location_connection(self):
        flight1 = Flight(
            flight_id="FL001",
            origin="JFK",
            destination="LHR",
            departure="2024-02-01T08:00:00Z",
            arrival="2024-02-01T15:00:00Z",
            aircraft="B747"
        )
        flight2 = Flight(
            flight_id="FL002",
            origin="JFK",  # Wrong! Should be LHR
            destination="CDG",
            departure="2024-02-01T17:00:00Z",
            arrival="2024-02-01T23:00:00Z",
            aircraft="A320"
        )
        
        roster = Roster()
        roster.assign("C001", flight1)
        roster.assign("C001", flight2)
        
        is_valid, errors = self.validator.validate_roster(roster)
        self.assertFalse(is_valid)
        self.assertTrue(any("LHR does not match JFK" in e for e in errors))
    
    # Test an invalid rest period (< 60 minutes).
    def test_invalid_rest_period(self):
        flight1 = Flight(
            flight_id="FL001",
            origin="JFK",
            destination="LHR",
            departure="2024-02-01T08:00:00Z",
            arrival="2024-02-01T15:00:00Z",
            aircraft="B747"
        )
        flight2 = Flight(
            flight_id="FL002",
            origin="LHR",
            destination="CDG",
            departure="2024-02-01T15:30:00Z",  # Only 30 minutes after arrival!
            arrival="2024-02-01T17:00:00Z",
            aircraft="A320"
        )
        
        roster = Roster()
        roster.assign("C001", flight1)
        roster.assign("C001", flight2)
        
        is_valid, errors = self.validator.validate_roster(roster)
        self.assertFalse(is_valid)
        self.assertTrue(any("Insufficient Rest" in e for e in errors))

# Tests for aircraft qualification validation.
class TestQualifications(unittest.TestCase):
    
    #Test that unqualified aircraft assignments are rejected."""
    def test_unqualified_aircraft(self):
        crew = Crew(
            crew_id="C002",
            home_base="JFK",
            qualifications="A320"  # Not qualified for B747
        )
        crew_dict = {"C002": crew}
        validator = RosterValidator(crew_dict)
        
        flight = Flight(
            flight_id="FL001",
            origin="JFK",
            destination="LHR",
            departure="2024-02-01T08:00:00Z",
            arrival="2024-02-01T15:00:00Z",
            aircraft="B747"  # Crew not qualified!
        )
        
        roster = Roster()
        roster.assign("C002", flight)

        is_valid, errors = validator.validate_roster(roster)
        self.assertFalse(is_valid)
        self.assertTrue(any("Not qualified" in e for e in errors))


if __name__ == '__main__':
    unittest.main()
