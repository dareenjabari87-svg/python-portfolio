
# Home Task 10 
# port_book.py

SERVICES = {
    22: "ssh",
    25: "smtp",
    53: "dns",
    80: "http",
    443: "https"
}


def describe(port):
    return SERVICES.get(port, "unknown")


def main():
    known = []
    unknown = []

    while True:
        value = input("Port (or done): ").strip()

        if value == "done":
            break

        if not value.isdigit():
            print("Not a number.")
            continue

        port = int(value)
        service = describe(port)

        print(f"\n{port}: {service}\n")

        if service == "unknown":
            unknown.append(port)
        else:
            known.append(port)

    print(f"Known: {len(known)}, Unknown: {len(unknown)}")
    print(f"Unknown ports: {sorted(unknown)}")


if __name__ == "__main__":
    main()
