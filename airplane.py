def schedule_flight(aircraft_available, crew_available, route_demand, time_slot):
    # Rule-based decision system
    if not aircraft_available:
        return "Cannot schedule flight: No aircraft available."
    if not crew_available:
        return "Cannot schedule flight: Crew not available."
    if route_demand == "low":
        return "Flight not scheduled: Route demand is low."
    if time_slot not in ["morning", "afternoon", "evening"]:
        return "Invalid time slot."

    # If all conditions are favorable
    return f"Flight scheduled successfully in the {time_slot} slot."

# Example usage
if __name__ == "__main__":
    print("Airline Scheduling Expert System")
    aircraft = input("Is aircraft available? (yes/no): ").lower() == "yes"
    crew = input("Is crew available? (yes/no): ").lower() == "yes"
    demand = input("Enter route demand (high/medium/low): ").lower()
    slot = input("Enter preferred time slot (morning/afternoon/evening): ").lower()

    result = schedule_flight(aircraft, crew, demand, slot)
    print("Result:", result)