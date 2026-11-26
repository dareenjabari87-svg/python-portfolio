
# fix_the_parser.py

LINE = "09:02 FAILED user=Admin ip=192.0.2.7"


def get_time(line):
    """Return the time from the log line."""

    # semantic: include the 5th character to get the full time
    return line[0:5]


def get_user(line):
    """Return the username in lowercase."""

    start = line.find("user=") + 5
    end = line.find(" ", start)
    user = line[start:end]

    # semantic: lower() returns a new string, so keep the result
    return user.lower()


def is_failed(line):
    """Return True if the line reports a failed login."""

    # semantic: the log uses uppercase FAILED
    return "failed" in line.lower()


def hide_first(user):
    """Replace the first letter of the username with a star."""

    # runtime: strings cannot be changed by index assignment
    user = "*" + user[1:]
    return user


print(f"Time: {get_time(LINE)}")
print(f"User: {get_user(LINE)}")
print(f"Failed: {is_failed(LINE)}")
print(f"Hidden: {hide_first('admin')}")

# runtime: len() is a function, not a string method
print(f"Length: {len(LINE)}")
