class NegativeValueError(Exception):
    pass


def steps_to_miles(steps):
    try:
        step_count = int(steps)
    except ValueError:
        raise ValueError("Exception: Non-Numeric Value Entered.")

    if step_count < 0:
        raise NegativeValueError("Exception: Negative Step Count Entered.")

    return step_count / 2000.0


if __name__ == "__main__":
    user_input = input("Enter # of Steps:> ")

    try:
        miles = steps_to_miles(user_input)
        print(f"{miles:.2f} miles")
    except (ValueError, NegativeValueError) as exc:
        print(exc)