"""Calculate weekly paycheck with regular and overtime hours beyond 40 hours

Input:
    """Hours worked, enetered by the user as a numeric value."""

Process:
    Reads the hours worked and calculates regular pay for up to 40 hours plus overtime pay at $30/hour for hours beyond 40.

Output:
    """The weekly paycheck mount, displayed to the user in the console."""

Typical usage example:
    Enter hours worked:45
    Weekly paycheck:$1,150.00

# === Constants ===
REGULAR_RATE = 20
OVERTIME_RATE = 30
REGULAR_HOURS_LIMIT = 40


# === Main Function ===
def main() -> None:
    """Run the optional paycheck calculator practice program."""

   hours_worked = float(input("Enter hours worked: "))

   if hours_worked <= REGULAR_HOURS_LIMIT:
        paycheck = hours_worked * REGULAR_RATE
   else:
        regular_pay = REGULAR_HOURS_LIMIT * REGULAR_RATE
        overtime_pay = (hours_worked - REGULAR_HOURS_LIMIT) * OVERTIME_RATE
        paycheck = regular_pay + overtime_pay

    print(f"Weekly paycheck: ${paycheck:.2f}")


# === Main Guard ===
if __name__ == "__main__":
    main()


# === References ===
AI. (11/28/2026). From https://github.com/GC-STEM/it140-m3-assignment/edit/main/src/paycheck_calculator.py
