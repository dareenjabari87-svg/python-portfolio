#username_policy.py


MIN_LENGTH = 3
MAX_LENGTH = 12


def clean(username):
    """Remove extra spaces and convert username to lowercase."""
    return username.strip().lower()


def bad_character(username):
    """Return the first character that is not allowed."""

    for char in username:
        if not (char.isalpha() or char.isdigit() or char == "_"):
            return char

    return ""


def policy_problem(username):
    """Return the first problem found in the username."""

    # Check username length
    if len(username) < MIN_LENGTH or len(username) > MAX_LENGTH:
        return "length must be 3 to 12."

    # Check the first character
    if not username[0].isalpha():
        return "it must start with a letter."

    char = bad_character(username)

    if char != "":
        return "the character " + char + " is not allowed."

    return ""


# Get and clean the username
username = input("New username: ")
username = clean(username)

problem = policy_problem(username)

if problem == "":
    print("Accepted [" + username + "].")
else:
    print("Rejected [" + username + "]: " + problem)
