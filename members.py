"""Adding and viewing members."""

from plans import choose_plan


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