'''
Utility functions for the Whamageddon 2026 project.
'''

import pandas as pd

from math import floor
from datetime import datetime

#### Transformations ####

def calculate_total_time(timestamp: pd.Timestamp, start_timestamp = "2026-12-01 00:00") -> float:
    ''' Calculate the total time elapsed before a timestamp as a number of days, without eliminating night hours '''
    start_dt = datetime.strptime(start_timestamp, "%Y-%m-%d %H:%M")
    # end_dt = datetime.strptime(timestamp, "%Y-%m-%d %H:%M")
    total_hours = (timestamp - start_dt).total_seconds() / 3600
    return total_hours / 24

def calculate_effective_time(timestamp: pd.Timestamp, night_bounds, start_timestamp = "2026-12-01 00:00") -> float:
    ''' Calculate the total time elpased before a timestamp as a number of days, eliminating night hours defined by night_bounds '''

    # Convert start time to a datetime object
    start_dt = datetime.strptime(start_timestamp, "%Y-%m-%d %H:%M")

    # Assume zero duration for the night if not specified
    if not night_bounds:
        raise ValueError("Night bounds must be specified. To calculate total time, use function calculate_total_time")

    # Convert night_bounds to datetime.time objects
    night_bounds = tuple(datetime.strptime(bound, "%H:%M").time() for bound in night_bounds)

    night_duration = abs((datetime.combine(start_dt.date(), night_bounds[1]) - datetime.combine(start_dt.date(), night_bounds[0])).seconds / 3600)
    day_duration = 24 - night_duration


    # Extract the time component of the end datetime
    end_time = timestamp.time()

    # Total time calculation - includes logic captiuring whether night begins before or after midnight
    total_hours = 0
    # Begin with the contribution from the day of elimination
    if night_bounds[0] <= night_bounds[1]: # Night does not cross midnight
        if end_time > night_bounds[0] and end_time < night_bounds[1]:
            raise ValueError("Set night bounds so that elimination events do not occur during the night")
        elif end_time <= night_bounds[0]:
            total_hours += end_time.hour + end_time.minute / 60
        elif end_time >= night_bounds[1]:
            total_hours += (end_time.hour + end_time.minute / 60) - night_duration

    if night_bounds[0] > night_bounds[1]: # Night crosses midnight
        if end_time > night_bounds[0] or end_time < night_bounds[1]:
            raise ValueError("Set night bounds so that elimination events do not occur during the night")
        elif end_time <= night_bounds[0] and end_time >= night_bounds[1]:
            # In this case, we only subtract the portion of the night that has passed before the end time on the day of elimination
            total_hours += end_time.hour + end_time.minute / 60 - (night_bounds[1].hour + night_bounds[1].minute / 60)


    # Determine the number of full days that have elapsed, and subtract off the night hours
    num_full_days = floor((timestamp - start_dt).days)
    total_hours += num_full_days * day_duration


    return total_hours / day_duration

def calculate_timestamp_from_effective_time(effective_time: float, night_bounds, start_timestamp = "2026-12-01 00:00") -> pd.Timestamp:
    ''' Convert effective days back to a timestamp, skipping the excluded night hours. '''

    # Define the start and end of the night period
    night_bounds = [datetime.strptime(bound, "%H:%M").time() for bound in night_bounds]
    night_start, night_end = [
        bound.hour + bound.minute / 60
        for bound in night_bounds
    ]

    night_duration = (night_end - night_start) % 24
    full_days = floor(effective_time)
    hours = (effective_time - full_days) * (24 - night_duration)
    if night_start <= night_end:
        if hours >= night_start:
            hours += night_duration
    else:
        hours += night_end

    return pd.Timestamp(start_timestamp) + pd.Timedelta(days=full_days, hours=hours)