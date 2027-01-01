"""Gym Membership Management System."""

PLANS = {
    "1": ("Monthly", 3000),
    "2": ("Quarterly", 8000),
    "3": ("Yearly", 28000),
}

ADD_MEMBER = "1"
VIEW_MEMBERS = "2"
EXIT = "3"


def choose_plan():
    """Show the plans and return the chosen (name, fee)."""
    for plan_number, (name, fee) in PLANS.items():
        print(f"  {plan_number}. {name} - Rs {fee}")

    choice = input("Choose a plan: ").strip()
    while choice not in PLANS:
        choice = input("Please enter 1, 2 or 3: ").strip()
    return PLANS[choice]


def ask_member_details():
    """Return (name, phone), or None if either is empty."""
    name = input("Member name: ").strip()
    phone = input("Phone number: ").strip()
    if not name or not phone:
        return None
    return name, phone


def create_member(name, phone, plan_name, fee):
    """Build a member record."""
    return {"name": name, "phone": phone, "plan": plan_name, "fee": fee}


def add_member(members):
    """Collect details and add a new member."""
    details = ask_member_details()
    if details is None:
        print("Name and phone cannot be empty.")
        return

    name, phone = details
    plan_name, fee = choose_plan()
    members.append(create_member(name, phone, plan_name, fee))
    print(f"{name} added.")


def format_member(number, member):
    """Return one member as a line of text."""
    return (f"{number}. {member['name']} | {member['phone']} | "
            f"{member['plan']} | Rs {member['fee']}")


def view_members(members):
    """Print all members."""
    if not members:
        print("No members yet.")
        return

    for number, member in enumerate(members, start=1):
        print(format_member(number, member))


def show_menu():
    """Print the main menu."""
    print("\n1. Add member\n2. View members\n3. Exit")


def main():
    members = []
    while True:
        show_menu()
        choice = input("Choose an option: ").strip()

        if choice == ADD_MEMBER:
            add_member(members)
        elif choice == VIEW_MEMBERS:
            view_members(members)
        elif choice == EXIT:
            print("Goodbye!")
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()