# Adaptive UI using AI/HCI

print("Adaptive User Interface Demo")
print("-" * 30)

experience = input("Select your experience level (Beginner, Intermediate, Advanced): ").lower()

usage_count = 0

while True:

    usage_count += 1

    print("\nMenu")
    print("1. View Profile")
    print("2. Search")
    print("3. Exit")

    choice = input("Enter option: ")

    if choice == "1":

        if experience == "beginner":
            print("\nPROFILE PAGE")
            print("This page displays your personal information.")
            print("You can view your details here.")

        elif experience == "intermediate":
            print("\nProfile information displayed.")

        else:
            print("\nProfile.")

    elif choice == "2":

        search = input("Enter search term: ")

        if experience == "beginner":
            print(f"Searching for: {search}")
            print("Please wait while results are being retrieved.")

        elif experience == "intermediate":
            print(f"Results for: {search}")

        else:
            print(f"{search} found")

    elif choice == "3":
        print("Goodbye")
        break

    else:
        print("Invalid option")

    # Adaptive behavior
    if usage_count >= 3 and experience == "beginner":
        print("\nAI Adaptation Activated")
        print("User appears more familiar with the system.")
        print("Interface will now show shorter instructions.")
        experience = "intermediate"