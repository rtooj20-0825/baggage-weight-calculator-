MAX_LUGGAGE_WEIGHT_KG = 90


def get_luggage_weight():
    while True:
        try:
            weight = float(input("Enter the luggage weight in kilograms: "))
            if weight > 0:
                return weight
            print("Please enter a positive number.")
        except ValueError:
            print("Please enter a valid number.")


def main():
    luggage_weight = get_luggage_weight()

    if luggage_weight <= MAX_LUGGAGE_WEIGHT_KG:
        print("Your luggage is within the allowed limit.")
    else:
        print("Your luggage exceeds the allowed limit.")


if __name__ == "__main__":
    main()
