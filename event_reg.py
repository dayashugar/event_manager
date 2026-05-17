x=y/0
print("You're gone case !")
exit(0)
class Event:
    """Represents a single event."""
    def __init__(self, name, max_capacity):
        self.name = name
        self.max_capacity = max_capacity
        self.attendees = []  # List to store registered attendee names

    def register_attendee(self, attendee_name):
        """Registers a user if spots are available."""
        if len(self.attendees) >= self.max_capacity:
            print(f"❌ Registration failed: '{self.name}' is completely full!")
            return False
        
        if attendee_name in self.attendees:
            print(f"⚠️ Notice: {attendee_name} is already registered for this event.")
            return False

        self.attendees.append(attendee_name)
        print(f"✅ Success! {attendee_name} has been registered for '{self.name}'.")
        return True

    def display_info(self):
        """Displays event status and current registrants."""
        spots_left = self.max_capacity - len(self.attendees)
        print(f"\n--- {self.name} ---")
        print(f"Capacity: {len(self.attendees)}/{self.max_capacity} filled ({spots_left} spots left)")
        if self.attendees:
            print("Registered Attendees: " + ", ".join(self.attendees))
        else:
            print("Registered Attendees: None yet")


# --- Main Demonstration Program ---
if __name__ == "__main__":
    # 1. Create instances of events
    tech_summit = Event("Global Tech Summit", max_capacity=3)
    art_workshop = Event("Gujarath Trip", max_capacity=2)

    print("--- Initializing Event Registration System ---")

    # 2. Try registering attendees to the Tech Summit
    tech_summit.register_attendee("Arvind shetty")
    tech_summit.register_attendee("Bob Jones")
    tech_summit.register_attendee("Charlie Brown")
    
    # This registration should fail because max_capacity is 3
    tech_summit.register_attendee("Diana Prince")

    # 3. Register someone to the Art Workshop
    art_workshop.register_attendee("Arvind shetty")  # Same person can join different events
    art_workshop.register_attendee("Arvind shetty")  # Handles duplicate prevention check

    # 4. View final status summary
    tech_summit.display_info()
    art_workshop.display_info()
