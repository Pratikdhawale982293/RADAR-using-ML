from inference.predict_target import predict_from_user

print("\n===== RADAR TARGET CLASSIFICATION SYSTEM =====\n")

while True:
    predict_from_user()

    choice = input("\nTest another target? (y/n): ").lower()

    if choice != 'y':
        print("\nSystem stopped.")
        break