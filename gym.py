"""Gym Membership Management System - version 1."""

PLANS = {
    "1": ("Monthly", 3000),
    "2": ("Quarterly", 8000),
    "3": ("Yearly", 28000),
}


def choose_plan():
    """Show the plans and return the chosen (name, fee)."""
    for key, (name, fee) in PLANS.items():
        print(f"  {key}. {name} - Rs {fee}")

    choice = input("Choose a plan: ").strip()
    while choice not in PLANS:
        choice = input("Please enter 1, 2 or 3: ").strip()
    return PLANS[choice]


def add_member(members):
    """Ask for member details and add the member to the list."""
    name = input("Member name: ").strip()
    phone = input("Phone number: ").strip()
    if not name or not phone:
        print("Name and phone cannot be empty.")
        return

    plan_name, fee = choose_plan()
    members.append({"name": name, "phone": phone, "plan": plan_name, "fee": fee})
    print(f"{name} added.")


def view_members(members):
    """Print all members."""
    if not members:
        print("No members yet.")
        return

    for number, member in enumerate(members, start=1):
        print(f"{number}. {member['name']} | {member['phone']} | "
              f"{member['plan']} | Rs {member['fee']}")


def main():
    members = []
    while True:
        print("\n1. Add member\n2. View members\n3. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_member(members)
        elif choice == "2":
            view_members(members)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
