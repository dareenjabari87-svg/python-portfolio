#ip_check.py


def is_valid_part(part):
    """Check if a part contains digits and is between 0 and 255."""

    # Check if the part contains digits only
    if not part.isdigit():
        return False

    # Check if the number is between 0 and 255
    if int(part) > 255:
        return False

    return True


def ip_problem(address):
    """Return the first problem found in the IPv4 address."""

    # Check the number of dots
    if address.count(".") != 3:
        return "it needs exactly 3 dots."

    parts = address.split(".")

    # Check each part of the address
    for part in parts:
        if part == "":
            return "a part is empty."

        if not is_valid_part(part):
            return part + " is not a number from 0 to 255."

    return ""


# Get the IP address from the user
address = input("IPv4 address: ").strip()

problem = ip_problem(address)

if problem == "":
    print(address + " is valid.")
else:
    print("Invalid: " + problem)
