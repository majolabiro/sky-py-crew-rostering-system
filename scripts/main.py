import json
from pathlib import Path
from data_loader import load_flights, load_crew
from scheduler import Scheduler


def main():

    # merr directory ku skripti ndodhet
    script_dir = Path(__file__).parent

    data_dir = script_dir / "data"

    output_file = script_dir / "roster_output.json"

    print("*" * 60)
    print("SkyPy Crew Rostering System")
    print("*" * 60)


    # 1. lexohen te dhenat nga csv file

    print("\n1. Loading data...")

    flights = load_flights(data_dir / "flights.csv")

    crew_list = load_crew(data_dir / "crew.csv")

    print(f"   Loaded {len(flights)} flights")
    print(f"   Loaded {len(crew_list)} crew members")


    print("\n   Flights:")
    for f in flights:
        print(f"     {f.flight_id}: {f.origin}->{f.destination} ({f.aircraft})")

    print("\n   Crew:")
    for c in crew_list:
        print(f"     {c.crew_id}: Base={c.home_base}, Quals={c.qualifications}")


    # 2. run scheduler

    print("\n2. Running scheduler...")
    print("*" * 40)

    # krijohet objekt scheduler me te dhenat e crew
    scheduler = Scheduler(crew_list)

    #kthen roster (dict)
    #kthen list me fluturime unassigned
    roster, unassigned = scheduler.schedule_flights(flights)


    # 3. Shfaq rezultatet

    print("\n3. Results:")
    print("*" * 40)
    print(roster)

    # Raporto fluturime qe nuk jan ber assign
    if unassigned:
        print(f"\n   Unassigned flights ({len(unassigned)}):")
        for f in unassigned:
            print(f"     {f.flight_id}: {f.origin}->{f.destination}")
    else:
        print("\n   All flights assigned!")

    
    # 4. Valido roster qe ndjek te gjitha rregullat
    
    print("\n4. Validating roster...")

    scheduler.validate_final_roster(roster)

    
    # 5. Eksporto rezultatet ne JSON
    
    print("\n5. Exporting to JSON...")

    # Konverto roster ne format dict per JSON
    roster_dict = roster.to_dict()

    # Shkruhet file
    with open(output_file, 'w') as f:
        json.dump(roster_dict, f, indent=2)

    print(f"   Saved to: {output_file}")
    print(f"\n   Output content:")
    print(json.dumps(roster_dict, indent=2))

    print("\n" + "*" * 60)
    print("Done!")
    print("*" * 60)


if __name__ == "__main__":
    main()
