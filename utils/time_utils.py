def time_to_minutes(time_str):
    hour, minute = time_str.split(":")
    return int(hour) * 60 + int(minute)

def same_slot(a, b):
    return a == b
