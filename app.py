from services.schedule_service import (
    load_data,
    find_conflicts,
    doctor_schedule,
    room_schedule,
    add_walk_in,
    cancel_appointment,
)
from services.billing_service import calculate_fee
from utils.formatter import format_fee, priority_color

def print_all():
    data = load_data()
    print("=== APPOINTMENTS ===")
    total_fees = 0
    for appointment in data["appointments"]:
        fee = calculate_fee(appointment)
        color = priority_color(appointment["priority"])
        total_fees = total_fees + fee

        print("Patient:", appointment["patient"])
        print("Doctor:", appointment["doctor"])
        print("Time:", appointment["time"])
        print("Room:", appointment["room"])
        print("Fee:", format_fee(fee))
        print("Color:", color)
        print("Status:", appointment["status"])
        print("----------------")
    print("TOTAL FEES:", format_fee(total_fees))
    print("CONFLICTS:", find_conflicts(data))

def main():
    while True:
        print("1 - Print appointments")
        print("2 - Add walk-in")
        print("3 - Cancel appointment")
        print("4 - Doctor schedule")
        print("5 - Room schedule")
        print("6 - Exit")
        op = input("Choose: ")

        if op == "1":
            print_all()
        elif op == "2":
            patient = input("Nome do paciente: ")
            doctor = input("Medico (Cardio/Ortho/Pediatrics): ")
            priority = input("Prioridade (normal/urgent/emergency): ")
            add_walk_in(patient, doctor, priority)
            print("Walk-in adicionado")
        elif op == "3":
            apt_id = int(input("ID do agendamento para cancelar: "))
            cancel_appointment(apt_id)
            print("Agendamento cancelado")
        elif op == "4":
            print("CARDIO SCHEDULE:", doctor_schedule(load_data(), "Cardio"))
        elif op == "5":
            print("ROOM 101 SCHEDULE:", room_schedule(load_data(), "101"))
        elif op == "6":
            break
        else:
            print("Invalid option")

if __name__ == "__main__":
    main()
