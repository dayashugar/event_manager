def register_event():
    # Database to store registrations: {event_name: [list of attendees]}
    registrations = {}

    print("--- Event Registration System ---")

    while True:
        # 1. Collect User Details
        name = input("\nEnter attendee name (or type 'exit' to stop): ").strip()
        if name.lower() == "exit":
            break

        age = input("Enter age: ").strip()
        phone = input("Enter phone number: ").strip()
        event = input("Enter event name to register for: ").strip().title()

        # 2. Create the attendee record
        attendee = {"name": name, "age": age, "phone": phone}

        # 3. Register the attendee to the event
        if event not in registrations:
            registrations[event] = []

        registrations[event].append(attendee)
        print(f"Success: {name} registered for '{event}'!")

    # 4. Display all registrations
    print("\n--- Final Registration Summary ---")
    if not registrations:
        print("No registrations recorded.")
    else:
        for event, attendees in registrations.items():
            print(f"\nEvent: {event}")
            print("-" * 30)
            for idx, person in enumerate(attendees, 1):
                print(
                    f"{idx}. {person['name']} (Age: {person['age']}) - Ph: {person['phone']}"
                )


if __name__ == "__main__":
    register_event()
