

def build_messages(name, cycle_day, phase, days_passed, days_left):
    welcome_message = f"""\
    Welcome to the Rhea, {name}!
    You can interact with the API  by sending POST requests to the /api/chat endpoint.
    Make sure to include the model and messages in your request payload.
    """
    farewell_message = f"""\
    Thank you for using the Rhea!
    We hope to see you again soon.  Goodbye {name}!"""

    current_state_message = f"""\
        You are currently on {phase} phase of the cycle. 
        You are {days_passed} days into the cycle and your next phase is {phase} phase, coming in {days_left}.
    """
    return welcome_message, farewell_message, current_state_message
