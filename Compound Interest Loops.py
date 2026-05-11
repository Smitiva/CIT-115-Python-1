'''while True loop:input can be requested indefinitely until valid input is entered '''

while True:      #.float.Prompt for 'Deposit' with loop until valid input is entered.
    try:
        fDeposit = float(input("What is the original deposit: "))
        if fDeposit <= 0:       #.confirms deposit is 0 or less
            print("Input must be positive numeric value.")
        else:
            break   #.breaks out of loop when valid input is entered
    except ValueError:
        print("Input must be positive numeric value.")
        #.if anything other than numerals is entered exception is executed and loops again


while True:     #.float.Prompt for 'Interest Rate' with loop until valid input is entered
    try:
        fInterestRate = float(input("Enter the annual interest rate percentage: "))
        if fInterestRate <= 0:  #.confirms that InterestRate value is 0 or greater
            print("Input must be positive numeric value.")
        else:
            break   #.breaks out of loop when valid value is entered
    except ValueError :
        print("Input must be positive numeric value.")
        # .if anything other than numerals is entered exception is executed and runs loop again


while True:     #.int.Prompt for 'Number of months' ,loop until valid unput is entered
    try:
        iNumMonths = int(input("Enter the number of months: "))
        if iNumMonths <= 0:  #. confirms that 'iNumMonths' is 0 or greater
            print("Input must be positive numeric value.")
        else:
            break   #.breaks out of loop when valid value is entered
    except ValueError :
        print("Input must be positive numeric value.")
        # .if anything other than numerals is entered exception is executed and runs loop again


while True:    #.float.Prompt for 'goal' they want to reach ,loop until valid input is entered
    try:
        fGoal = float(input("Enter your savings goal (can be '0' but not negative): "))
        if fGoal < 0:   #.confirms if goal input is less that 0
            print("Input must be 0 or greater.")
        else:
            break   #.breaks out of loop when valid value is entered
    except ValueError:
        print("Input must be positive numeric value.")
        # .if anything other than numerals is entered exception is executed and runs loop again

#.convert yearly Interest Rate to monthly Interest Rate
fltMonthlyRate = (fInterestRate / 100) / 12

#.Loop and calculate to display balance for each month with interest
print("\nMonthly Account Balance:")

#.starts at first deposit
fBalance = fDeposit

#.loop through each month with added interest rate
for iMonth in range(1, iNumMonths + 1):

    fInterest = fBalance * fltMonthlyRate
    #.calculates interest

    fBalance += fInterest
    #.adds interest to balance

    print(f"Month {iMonth}: ${fBalance:,.2f}")
    #.display monthly compounded interest with $ separator and 2nd decimal

# Loop to predict months required until goal is reached
if fGoal > fDeposit:

    # .starts at first deposit
    fBalanceForGoal = fDeposit

    #.starting counter for months to goal
    iMonthsToGoal = 0

    #.loop to keep compounding monthly until goal is reached or exceeded
    while fBalanceForGoal < fGoal:

        #.calculates predicted current interest
        curInterest = fBalanceForGoal * fltMonthlyRate

        #.adds interest to balance of every month
        fBalanceForGoal += curInterest

        #.counter for months till goal
        iMonthsToGoal += 1

    #.display number months until goal is reached
    print(f"\nIt will take {iMonthsToGoal:,} months to reach your goal of ${fGoal:,.2f}.")

#.print if goal is set to 0
elif fGoal == 0:
    print("\nNo goal set.")

#.print when goal is already reached
else:
    print("\nGoal is already reached.")