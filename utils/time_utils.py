def time_to_minutes(time_str):
    hour, minute = time_str.split(":")
    return int(hour) * 60 + int(minute)

def compare_time(a, b):
    return time_to_minutes(a) - time_to_minutes(b)

def same_slot(a, b):
    return a == b
