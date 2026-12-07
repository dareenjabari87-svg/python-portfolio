
# Home Task 10
# ip_counter.py

def count_ips(ips):
    counts = {}

    for ip in ips:
        counts[ip] = counts.get(ip, 0) + 1

    return counts


def most_frequent(counts):
    most_ip = None
    highest_count = 0

    # Check IPs in sorted order to keep the first in a tie
    for ip in sorted(counts):
        if counts[ip] > highest_count:
            most_ip = ip
            highest_count = counts[ip]

    return (most_ip, highest_count)


def main():
    addresses = input("IP addresses: ").split()

    if not addresses:
        print("No addresses.")
        return

    counts = count_ips(addresses)

    print(f"\nTotal: {len(addresses)}")
    print(f"\nUnique: {len(counts)}")

    for ip in sorted(counts):
        print(f"\n{ip}: {counts[ip]}")

    ip, count = most_frequent(counts)
    print(f"\nMost frequent: {ip} ({count})")


if __name__ == "__main__":
    main()
