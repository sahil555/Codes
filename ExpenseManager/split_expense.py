from abc import ABC, abstractmethod
from collections import defaultdict

class User:
    def __init__(self, user_id: str, name: str, email: str):
        self.user_id = user_id
        self.name = name
        self.email = email

class Split(ABC):
    def __init__(self, user: User):
        self.user = user
        self.amount = 0.0

class EqualSplit(Split):
    pass

class ExactSplit(Split):
    def __init__(self, user: User, amount: float):
        super().__init__(user)
        self.amount = amount

class PercentSplit(Split):
    def __init__(self, user: User, percent: float):
        super().__init__(user)
        self.percent = percent

class ExpenseType:
    EQUAL = "EQUAL"
    EXACT = "EXACT"
    PERCENT = "PERCENT"

class Expense:
    def __init__(self, expense_id: str, amount: float, paid_by: User, splits: list[Split], expense_type: str):
        self.expense_id = expense_id
        self.amount = amount
        self.paid_by = paid_by
        self.splits = splits
        self.expense_type = expense_type

class ExpenseManager:
    def __init__(self):
        self.users: dict[str, User] = {}
        self.expenses: list[Expense] = []
        # balances[user1][user2] means user1 owes user2 amount
        self.balance_sheet: dict[str, dict[str, float]] = defaultdict(lambda: defaultdict(float))

    def add_user(self, user: User):
        self.users[user.user_id] = user

    def add_expense(self, expense_id: str, amount: float, paid_by_id: str, splits: list[Split], expense_type: str):
        paid_by = self.users[paid_by_id]

        # Process splits based on type
        if expense_type == ExpenseType.EQUAL:
            split_amount = amount / len(splits)
            for split in splits:
                split.amount = split_amount

        elif expense_type == ExpenseType.EXACT:
            total_exact = sum(s.amount for s in splits)
            if total_exact != amount:
                raise ValueError("Sum of exact splits does not match total amount.")

        elif expense_type == ExpenseType.PERCENT:
            total_percent = sum(s.percent for s in splits)
            if total_percent != 100.0:
                raise ValueError("Sum of percentages must equal 100.")
            for split in splits:
                split.amount = (amount * split.percent) / 100.0

        # Create and store expense
        expense = Expense(expense_id, amount, paid_by, splits, expense_type)
        self.expenses.append(expense)

        # Update balance sheet
        for split in splits:
            borrower = split.user
            if paid_by.user_id != borrower.user_id:
                # borrower owes paid_by
                self.balance_sheet[borrower.user_id][paid_by.user_id] += split.amount
                # paid_by is owed by borrower (negative for borrower relative to paid_by)
                self.balance_sheet[paid_by.user_id][borrower.user_id] -= split.amount

    def show_balance(self, user_id: str):
        user = self.users[user_id]
        has_zero_balances = True
        print(f"--- Balances for {user.name} ---")
        
        for other_user_id, amount in self.balance_sheet[user_id].items():
            other_user = self.users[other_user_id]
            if amount > 0:
                print(f"  {user.name} owes {other_user.name}: ${amount:.2f}")
                has_zero_balances = False
            elif amount < 0:
                print(f"  {other_user.name} owes {user.name}: ${-amount:.2f}")
                has_zero_balances = False

        if has_zero_balances:
            print("  No balances / All settled up.")

    def show_all_balances(self):
        print("\n=== Global Balance Sheet ===")
        printed = False
        for user_id, balances in self.balance_sheet.items():
            for other_user_id, amount in balances.items():
                if amount > 0:
                    print(f"{self.users[user_id].name} owes {self.users[other_user_id].name}: ${amount:.2f}")
                    printed = True
        if not printed:
            print("No balances found.")

if __name__ == "__main__":
    manager = ExpenseManager()

    # 1. Register Users
    u1 = User("U1", "Alice", "alice@example.com")
    u2 = User("U2", "Bob", "bob@example.com")
    u3 = User("U3", "Charlie", "charlie@example.com")

    manager.add_user(u1)
    manager.add_user(u2)
    manager.add_user(u3)

    # 2. Add an Equal Expense (Alice pays $300 split equally among Alice, Bob, Charlie)
    splits_equal = [EqualSplit(u1), EqualSplit(u2), EqualSplit(u3)]
    manager.add_expense("E1", 300.0, "U1", splits_equal, ExpenseType.EQUAL)

    # 3. Add an Exact Expense (Bob pays $100: Alice owes $20, Charlie owes $80)
    splits_exact = [ExactSplit(u1, 20.0), ExactSplit(u3, 80.0)]
    manager.add_expense("E2", 100.0, "U2", splits_exact, ExpenseType.EXACT)

    # 4. Show Individual and Global Balances
    print()
    manager.show_balance("U1")
    print()
    manager.show_balance("U2")
    print()
    manager.show_all_balances()