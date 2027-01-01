"""Membership plans."""

PLANS = {
    "1": ("Monthly", 3000),
    "2": ("Quarterly", 8000),
    "3": ("Yearly", 28000),
}


def choose_plan():
    """Show the plans and return the chosen (name, fee)."""
    for plan_number, (name, fee) in PLANS.items():
        print(f"  {plan_number}. {name} - Rs {fee}")

    choice = input("Choose a plan: ").strip()
    while choice not in PLANS:
        choice = input("Please enter 1, 2 or 3: ").strip()
    return PLANS[choice]