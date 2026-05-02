medical_cause = input("did you have a medical cause? (y/n):").strip().upper()

if medical_cause == 'Y':
    print("you are not allowed")
else:
    atten = int(input("Enter the attendance of the students :"))

    if atten >= 75:
        print("Allowed")
    else:
        print("not allowed")