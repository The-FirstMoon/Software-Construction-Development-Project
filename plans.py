"""Membership plans."""

from abc import ABC, abstractmethod

MONTHLY_FEE = 3000


class Plan(ABC):
    """What every membership plan must provide."""

    name = ""

    @abstractmethod
    def fee(self):
        """Return the price in rupees."""


class MonthlyPlan(Plan):
    name = "Monthly"

    def fee(self):
        return MONTHLY_FEE


class QuarterlyPlan(Plan):
    name = "Quarterly"

    def fee(self):
        return 3 * MONTHLY_FEE - 1000


class YearlyPlan(Plan):
    name = "Yearly"

    def fee(self):
        return 12 * MONTHLY_FEE - 8000


PLANS = {"1": MonthlyPlan(), "2": QuarterlyPlan(), "3": YearlyPlan()}


def choose_plan():
    """Show the plans and return the chosen one."""
    for plan_number, plan in PLANS.items():
        print(f"  {plan_number}. {plan.name} - Rs {plan.fee()}")

    choice = input("Choose a plan: ").strip()
    while choice not in PLANS:
        choice = input("Please enter 1, 2 or 3: ").strip()
    return PLANS[choice]