# EXPERIMENT 5.2 - Dynamic Study Buddy App
student = {
    "name": input("Enter student name: "),
    "last_topic": input("Enter last studied topic: "),
    "weak_topic": input("Enter weak topic: "),
    "last_marks": input("Enter marks (e.g., 4/10): ")
}

# Function to display study buddy
def study_buddy():
    print(f"\nHi {student['name']}!")
    print(f"Last time we studied {student['last_topic']}.")
    print(f"You scored {student['last_marks']} in {student['weak_topic']}.")
    print(f"Let's revise {student['weak_topic']} today!")

# Function to display stored values
def show_storage():
    print("\n===== STORED DATA (PYTHON DICTIONARY) =====")
    print("Storage Location: Variable 'student'")
    print("Storage Type: Dictionary")
    print("Storage Medium: RAM (Temporary Memory)")
    print("\nStored Fields:")

    for key, value in student.items():
        print(f"{key} : {value}")

    print("\nComplete Dictionary:")
    print(student)

study_buddy()

# Display initially stored values
show_storage()

while True:
    choice = input("\nStart a new study session? (yes/no): ").lower()

    if choice == "no":
        print("Goodbye! Keep learning.")
        break

    elif choice == "yes":

        student["last_topic"] = input("Enter today's topic: ")
        student["weak_topic"] = input("Enter weak topic: ")
        student["last_marks"] = input("Enter today's marks: ")

        print("\n--- Updated Study Buddy ---")
        study_buddy()

        # Display updated stored values
        show_storage()

    else:
        print("Please enter yes or no.")
