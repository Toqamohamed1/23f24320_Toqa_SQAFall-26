booked_slots = ["2027-01-05 09:00",
                "2027-01-05 10:00",
                "2027-01-05 11:00"]

requested_slot = input("Enter date and time (YYYY-MM-DD HH:MM): ")

is_booked = False

for slot in booked_slots:
    if slot == requested_slot:
        is_booked = True
        break

if is_booked:
    print("Booking rejected. Slot already reserved.")
else:
    booked_slots.append(requested_slot)
    print("Booking confirmed successfully.")
