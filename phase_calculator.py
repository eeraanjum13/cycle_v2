from datetime import datetime, timedelta

# needs more work, info is not accurate
def menstrual_cycle_info(last_period_date: str, cycle_length: int = 28):
    """
    last_period_date: string in 'YYYY-MM-DD' format
    cycle_length: default 28 days, can be customized

    Returns:
        {
            "cycle_day": int,
            "phase": str,
            "days_left": int
        }
    """

    # Convert input string to date object
    last_period = datetime.strptime(last_period_date, "%Y-%m-%d").date() 
    today = datetime.now().date()

    # Calculate days passed since the period started
    days_passed = (today - last_period).days

    # Cycle day calculation
    cycle_day = (days_passed % cycle_length) + 1  # +1 because day count starts at 1

    # Next cycle
    days_left = cycle_length - cycle_day

    # Determine phase
    if cycle_day <= 5:
        phase = "Menstrual Phase"
    elif 6 <= cycle_day <= 13:
        phase = "Follicular Phase"
    elif 14 <= cycle_day <= 16:
        phase = "Ovulation Phase"
    else:
        phase = "Luteal Phase"
    
    

    return cycle_day, phase, days_passed, days_left
