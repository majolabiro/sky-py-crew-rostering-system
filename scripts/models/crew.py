from typing import List, Set

class Crew:

    def __init__(
        self,
        crew_id: str,
        home_base: str,
        qualifications: str
    ):
        self.crew_id = crew_id
        self.home_base = home_base.upper()
        self.qualifications: Set[str] = self._parse_qualifications(qualifications)

    #parsimi i kualifikimeve "B747;A320" -> {"B747", "A320"}
    def _parse_qualifications(self, quals_string: str) -> Set[str]:
        if not quals_string:
            return set()

        # Set comprehension: split by ';', clean each part, convert to uppercase
        return {part.strip().upper() for part in quals_string.split(';') if part.strip()}

    #kontrollon nese kualifikimi ekziston ne listen e kualifikimeve.
    def is_qualified_for(self, aircraft: str) -> bool:
        return aircraft.upper() in self.qualifications
    
    #string of crew member
    def __repr__(self) -> str:
        return f"Crew({self.crew_id}: Base={self.home_base}, Quals={self.qualifications})"
