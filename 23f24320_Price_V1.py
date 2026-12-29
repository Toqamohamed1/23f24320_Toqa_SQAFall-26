price_per_session = 20

sessions = int(input("Enter number of sessions: "))

if sessions > 0:
    total = sessions * price_per_session
    print("Total booking cost:", total, "OMR")
else:
    print("Invalid number of sessions.")
