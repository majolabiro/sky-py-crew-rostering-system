# SkyPy Crew Rostering System

A backend engine to manage crew schedules for an airline. The system ingests flight and crew data, builds a roster structure, and implements an algorithm to assign flights to crew members while adhering to aviation rules.

## Problem Statement

Airlines need to assign crew members to flights efficiently while following strict rules:
- Crew must be **qualified** for the aircraft type
- Crew must be at the **correct location** (can't teleport between airports)
- Crew must have **adequate rest** between flights (minimum 60 minutes)

This system solves that problem automatically.

## Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                           main.py                               │
│                    (Orchestrates workflow)                      │
└─────────────────────────────────────────────────────────────────┘
                                │
          ┌─────────────────────┼─────────────────────┐
          ▼                     ▼                     ▼
┌──────────────────┐  ┌──────────────────┐  ┌──────────────────┐
│   data_loader.py │  │   scheduler.py   │  │     roster.py    │
│  (CSV parsing)   │  │ (Assignment algo)│  │ (Data structure) │
└──────────────────┘  └──────────────────┘  └──────────────────┘
          │                     │
          ▼                     ▼
┌──────────────────┐  ┌──────────────────┐
│  models/         │  │   validator.py   │
│  - flight.py     │  │  (Rules engine)  │
│  - crew.py       │  │                  │
└──────────────────┘  └──────────────────┘
```

## Project Structure

```
sky-py-crew-rostering-system/
├── README.md
├── requirements.txt
├── requirements-dev.txt
└── scripts/
    ├── main.py              # Entry point
    ├── data_loader.py       # CSV file parsing
    ├── scheduler.py         # Scheduling algorithm
    ├── roster.py            # Roster data structure
    ├── validator.py         # Rules validation engine
    ├── test_roster.py       # Unit tests
    ├── models/
    │   ├── __init__.py
    │   ├── flight.py        # Flight data model
    │   └── crew.py          # Crew data model
    └── data/
        ├── flights.csv      # Flight schedule input
        └── crew.csv         # Crew members input
```

## Installation

```bash
# Clone the repository
git clone <repository-url>
cd sky-py-crew-rostering-system

# No external dependencies required (Python 3.8+ standard library only)
```

## Usage

```bash
# Run the scheduler
cd scripts
python main.py

# Run tests
python test_roster.py
```

## Data Format

### flights.csv
| Column | Description | Example |
|--------|-------------|---------|
| flight_id | Unique identifier | FL001 |
| origin | Departure airport code | JFK |
| destination | Arrival airport code | LHR |
| departure | ISO 8601 timestamp | 2024-02-01T08:00:00Z |
| arrival | ISO 8601 timestamp | 2024-02-01T15:00:00Z |
| aircraft | Aircraft type | B747 |

### crew.csv
| Column | Description | Example |
|--------|-------------|---------|
| crew_id | Unique identifier | C001 |
| home_base | Home airport code | JFK |
| qualifications | Semicolon-separated aircraft types | B747;A320 |

## Validation Rules

The `RosterValidator` enforces three rules:

| Rule | Description | Example Violation |
|------|-------------|-------------------|
| **Qualification** | Crew must be certified for aircraft | B747 pilot assigned to A380 |
| **Location Continuity** | Next flight departs from current location | Crew in LHR assigned to JFK departure |
| **Minimum Rest** | 60+ minutes between flights | 30-minute turnaround |

## Scheduling Algorithm

The system uses a **Greedy First-Fit** algorithm:

1. Sort all flights by departure time (earliest first)
2. For each flight, try to assign to the first available crew member who:
   - Is qualified for the aircraft type
   - Is at the departure airport
   - Has had enough rest since their last flight
3. If no crew member fits, mark the flight as unassigned

### Time Complexity
**O(F × C)** where F = number of flights, C = number of crew members

### Trade-offs
| Pros | Cons |
|------|------|
| Simple to understand and debug | May not find optimal solution |
| Fast execution | Doesn't minimize total crew used |
| Deterministic results | Order-dependent assignments |

## Unit Tests

Tests cover the 3 required scenarios:
1. **Valid connection** - JFK→LHR, LHR→CDG (passes)
2. **Invalid location** - JFK→LHR, JFK→CDG (fails - can't teleport)
3. **Invalid rest period** - Less than 60 minutes between flights (fails)

```bash
cd scripts
python test_roster.py
```

## Output Format

The system exports a JSON file:

```json
{
  "C001": ["FL001", "FL002", "FL005"],
  "C002": ["FL003"],
  "C004": ["FL004", "FL007"]
}
```

## Example Output

```
============================================================
SkyPy Crew Rostering System
============================================================

1. Loading data...
   Loaded 8 flights
   Loaded 4 crew members

2. Running scheduler...
   Assigned FL001 to C001
   Assigned FL002 to C001
   ...

3. Results:
   Roster:
     C001: ['FL001', 'FL002', 'FL005', 'FL006', 'FL008']
     C002: ['FL003']
     C004: ['FL004', 'FL007']

   All flights assigned!

4. Validating roster...
   Roster validation passed!

5. Exporting to JSON...
   Saved to: roster_output.json
```

## Technologies Used

- **Python 3.8+**
- **Standard Library Only** - csv, json, datetime, pathlib, unittest
- **No External Dependencies**

---

*This project demonstrates Object-Oriented Design, Algorithm Implementation, and Clean Code Practices.*
