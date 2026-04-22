import json
from config import DATA_FILE
from services.billing_service import calculate_fee_again
from utils.time_utils import same_slot

def load_data():
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f)

def find_conflicts(data):
    conflicts = []
    appointments = data["appointments"]

    for i in range(len(appointments)):
        for j in range(len(appointments)):
            if i != j:
                same_doctor = appointments[i]["doctor"] == appointments[j]["doctor"]
                same_time_value = same_slot(appointments[i]["time"], appointments[j]["time"])
                same_room = appointments[i]["room"] == appointments[j]["room"]
                if same_doctor and same_time_value:
                    conflicts.append((appointments[i]["id"], appointments[j]["id"], "doctor"))
                if same_room and same_time_value:
                    conflicts.append((appointments[i]["id"], appointments[j]["id"], "room"))
    return conflicts

def doctor_schedule(data, doctor_name):
    result = []
    for appointment in data["appointments"]:
        if appointment["doctor"] == doctor_name:
            fee = calculate_fee_again(appointment)
            result.append({
                "patient": appointment["patient"],
                "time": appointment["time"],
                "priority": appointment["priority"],
                "fee": fee,
                "room": appointment["room"],
                "status": appointment["status"]
            })
    return result

def room_schedule(data, room_name):
    result = []
    for appointment in data["appointments"]:
        if appointment["room"] == room_name:
            fee = calculate_fee_again(appointment)
            result.append({
                "patient": appointment["patient"],
                "doctor": appointment["doctor"],
                "time": appointment["time"],
                "fee": fee,
                "status": appointment["status"]
            })
    return result

def add_walk_in(patient, doctor, priority):
    data = load_data()
    new_time = "17:00"
    if priority == "normal":
        new_time = "17:00"
    elif priority == "urgent":
        new_time = "16:30"
    elif priority == "emergency":
        new_time = "00:00"

    room = "104"
    if doctor == "Cardio":
        room = "101"
    elif doctor == "Ortho":
        room = "102"
    elif doctor == "Pediatrics":
        room = "103"

    data["appointments"].append({
        "id": len(data["appointments"]) + 1,
        "patient": patient,
        "doctor": doctor,
        "time": new_time,
        "insurance": "C",
        "priority": priority,
        "status": "scheduled",
        "room": room
    })
    save_data(data)

def cancel_appointment(appointment_id):
    data = load_data()
    for appointment in data["appointments"]:
        if appointment["id"] == appointment_id:
            appointment["status"] = "cancelled"
    save_data(data)
