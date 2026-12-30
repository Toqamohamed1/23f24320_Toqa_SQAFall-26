from datetime import datetime

booked_slots = [
    "2027-01-05 09:00",
    "2027-01-05 10:00",
    "2027-01-05 11:00"
]

def validate_slot(slot):
    try:
        parsed = datetime.strptime(slot, "%Y-%m-%d %H:%M")
        return parsed.strftime("%Y-%m-%d %H:%M") == slot
    except ValueError:
        return False

def check_booking(slot):
    return slot in booked_slots

requested_slot = input("Enter booking date and time (YYYY-MM-DD HH:MM): ")

if not validate_slot(requested_slot):
    print("Invalid date or time.")

elif check_booking(requested_slot):
    print("Booking rejected. Slot already reserved.")

else:
    booked_slots.append(requested_slot)
    print("Booking confirmed successfully.")