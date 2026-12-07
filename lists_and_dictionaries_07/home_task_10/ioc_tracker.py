
# Home Task 10 
# ioc_tracker.py

# Track indicators of compromise (IOCs) in a login log.

ALERT_LIMIT = 3

LOG = [
    ("09:01", "OK", "sara", "192.0.2.5"),
    ("09:02", "FAILED", "admin", "192.0.2.7"),
    ("09:03", "FAILED", "root", "192.0.2.7"),
    ("09:04", "FAILED", "admin", "203.0.113.9"),
    ("09:05", "OK", "omar", "198.51.100.4"),
    ("09:06", "FAILED", "admin", "192.0.2.7"),
    ("09:07", "FAILED", "sara", "198.51.100.4"),
    ("09:08", "OK", "lina", "192.0.2.5"),
    ("09:09", "FAILED", "root", "203.0.113.9"),
    ("09:10", "FAILED", "guest", "192.0.2.7"),
]

BLOCKLIST = {"203.0.113.9", "198.51.100.66"}

watchlist = set()


# Returns a list containing only failed login events.
def failed_events():
    """Return the FAILED tuples of LOG."""

    return [event for event in LOG if event[1] == "FAILED"]


# Counts how many events belong to each IP address.
def count_by_ip(events):
    """Return a dictionary: IP -> number of events."""

    counts = {}

    for event in events:
        ip = event[3]
        counts[ip] = counts.get(ip, 0) + 1

    return counts


# Returns all usernames without repetition.
def users_of(events):
    """Return the user names in events."""

    users = set()

    for event in events:
        users.add(event[2])

    return users


# Groups IP addresses according to their usernames.
def group_by_user(events):
    """Return user -> list of IPs."""

    groups = {}

    for event in events:
        user = event[2]
        ip = event[3]

        if user not in groups:
            groups[user] = []

        groups[user].append(ip)

    return groups


# Finds the IP with the highest count.
def top_ip(counts):
    """Return the IP with the largest count as a tuple."""

    best_ip = None
    highest_count = 0

    for ip in sorted(counts):
        if counts[ip] > highest_count:
            best_ip = ip
            highest_count = counts[ip]

    return (best_ip, highest_count)


# Displays the total events, failures, unique IPs and users with failures.
def show_summary():
    """Display the general log summary."""

    failures = failed_events()
    counts = count_by_ip(LOG)
    users = users_of(failures)

    print(f"\nEvents: {len(LOG)}")
    print(f"Failed: {len(failures)}")
    print(f"Unique IPs: {len(counts)}")
    print(f"Users with failures: {', '.join(sorted(users))}")


# Displays failure counts for each IP and identifies the top IP.
def show_counts():
    """Display failures per IP and the top IP."""

    counts = count_by_ip(failed_events())

    for ip in sorted(counts):
        alert = " ALERT" if counts[ip] >= ALERT_LIMIT else ""
        print(f"\n{ip}: {counts[ip]}{alert}")

    ip, count = top_ip(counts)
    print(f"\nTop: {ip} ({count})")


# Searches for a user and displays their failed login information.
def show_user(user):
    """Display one user's failures and IPs."""

    user = user.strip().lower()
    groups = group_by_user(failed_events())

    if user not in groups:
        print(f"\nNo failures for {user}.")
        return

    ips = sorted(set(groups[user]))

    print(
        f"\n{user}: {len(groups[user])} failures "
        f"from {', '.join(ips)}"
    )


# Checks which block-listed IP addresses appear in the log.
def show_blocked():
    """Display block-listed IPs seen in LOG."""

    log_ips = {event[3] for event in LOG}
    blocked = sorted(BLOCKLIST & log_ips)

    print(f"\nBlock-listed IPs seen: {', '.join(blocked)}")


# Adds an IP address to the watchlist and displays its event count.
def watch(ip):
    """Add an IP to watchlist and display its event count."""

    ip = ip.strip()

    if ip in watchlist:
        print("\nAlready watched.")
    else:
        watchlist.add(ip)
        counts = count_by_ip(LOG)
        print(f"\nWatching {ip}: {counts.get(ip, 0)} events")

    print(f"\nWatchlist: {', '.join(sorted(watchlist))}")


# Displays the menu and runs the selected function.
def show_menu():
    """Display the menu and handle user choices."""

    print("IOC TRACKER")
    print("\n1. Summary")
    print("\n2. Failures by IP")
    print("\n3. Look up a user")
    print("\n4. Block-list check")
    print("\n5. Watch an IP")
    print("\nq. Quit")

    while True:
        choice = input("\nChoice: ").strip().lower()

        if choice == "1":
            show_summary()

        elif choice == "2":
            show_counts()

        elif choice == "3":
            user = input("\nUser: ")
            show_user(user)

        elif choice == "4":
            show_blocked()

        elif choice == "5":
            ip = input("\nIP: ")
            watch(ip)

        elif choice == "q":
            print("\nBye.")
            break

        else:
            print("\nUnknown choice.")


if __name__ == "__main__":
    show_menu()
