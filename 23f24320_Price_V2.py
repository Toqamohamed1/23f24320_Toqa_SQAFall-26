price_per_session = 20

def calculate_price(sessions):
    return sessions * price_per_session

try:
    sessions = int(input("Enter number of sessions: "))

    if sessions > 0:
        total = calculate_price(sessions)
        print("Total cost:", total, "OMR")
    else:
        print("Invalid number of sessions.")

except ValueError:
    print("Please enter a valid integer.")