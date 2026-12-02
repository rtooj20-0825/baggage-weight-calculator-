
# Airline Baggage Weight Calculator

def calculate_baggage():
    print("Welcome to Airline Baggage Calculator")

    # Ask the user to enter baggage weight
    weight = float(input("Enter baggage weight in kg: "))

    # Set the maximum allowed weight
    limit = 90

    # Check baggage weight
    if weight < 0:
        print("Invalid weight. Please enter a positive number.")
    elif weight <= limit:
        print("Your baggage is within the allowed limit.")
    else:
        extra = weight - limit
        print("Your baggage exceeds the allowed limit.")
        print("Extra weight:", extra, "kg")


# Call the function
calculate_baggage()
