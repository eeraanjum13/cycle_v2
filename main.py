from content import build_messages
from phase_calculator import menstrual_cycle_info

def messages():
    name = 'Alice'
    cycle_day, phase, days_passed, days_left= menstrual_cycle_info("2025-12-01")
    return build_messages(name, cycle_day, phase, days_passed, days_left)

def main():
    welcome_message, farewell_message, current_state_message = messages()
    if welcome_message and farewell_message and current_state_message:
        print("Welcome Message:")
        print(welcome_message)
        print("\nFarewell Message:")
        print(farewell_message)
        print("\nCurrent State Message:")
        print(current_state_message)
    else:
        print("Failed to build messages.")

if __name__ == "__main__":
    main()
    