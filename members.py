"""Adding and viewing members."""

from plans import choose_plan

class Member:
    """A gym member."""

    def __init__(self, name, phone, plan_name, fee):
        self.name = name
        self.phone = phone
        self.plan_name = plan_name
        self.fee = fee

    def describe(self):
        """Return the member as a line of text."""
        return f"{self.name} | {self.phone} | {self.plan_name} | Rs {self.fee}"

def ask_member_details():
    """Return (name, phone), or None if either is empty."""
    name = input("Member name: ").strip()
    phone = input("Phone number: ").strip()
    if not name or not phone:
        return None
    return name, phone



def add_member(members):
    """Collect details and add a new member."""
    details = ask_member_details()
    if details is None:
        print("Name and phone cannot be empty.")
        return

    name, phone = details
    plan_name, fee = choose_plan()
    members.append(Member(name, phone, plan_name, fee))
    print(f"{name} added.")




def view_members(members):
    """Print all members."""
    if not members:
        print("No members yet.")
        return

    for number, member in enumerate(members, start=1):
        print(f"{number}. {member.describe()}")