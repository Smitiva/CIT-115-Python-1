#.Name:Xavier Smit
#.Assignment:Real Estate with Lists
#.Reflection:The Assignment wasn't just a task but a program that can be used in real life real estate analysis , not
#just theoretical.
#>.Tried my best to ensure valid input validation throughout the program to avoid any crashes that might pop up.
#>.Having to avoid using the math module on python for the median calculation sounded more overwhelming than what it
# actually was in practice.
#A list is a "variable" that can store a multiple values of multiple types, they are ordered and "Mutable" (values are
# modified inside the list)
#>.Lists could have been used to store all my letter grades in a list instead of a plethora of if/elif statements. I
# could have called a single function to calculate letter grade.

def get_FloatInput(sPromptXSS):
    '''Prompt the user to enter numeric input and return float'''

#   Keep asking until the function gets valid input and returns it
    while True:
        try:

#           Get input and try to convert it to a float
            fValueXSS = float(input(sPromptXSS))

#           Check whether the number is valid for this program
#           Sales values must be greater than zero
            if fValueXSS <= 0:

#               If input is non-numeral , this line will raise
#               a ValueError and control will jump to the except block to print Error message
                print("Error: Enter a positive, non-zero sales value.")
                continue  #Loops again.


#           When input is a valid, return's it
            return fValueXSS

        except ValueError:
#           Error message for non-numeral input
            print("Error: Numeric input is required.")


def get_Median(fSales_PriceXSS):
    '''Return the median of listSalesPriceXSS as a float'''

#   Count how many values are in the list.
    iCountXSS = len(fSales_PriceXSS)

#.              EXAMPLE:
#.  if index count is 9, median is 5.
#.  If index count is 5, median is 3.
#.  If index count is 7, median is 4.

#   Find middle index using integer division
    iMiddle_IndexXSS = iCountXSS // 2

#   Calculation if list length has an 'odd' value, the median is the middle value
    if iCountXSS % 2 == 1:
        return float(fSales_PriceXSS[iMiddle_IndexXSS])

#   Calculation if list length is 'even' value, the median
#   will be the average of the two middle values.
    fMedianXSS = (fSales_PriceXSS[iMiddle_IndexXSS - 1] + fSales_PriceXSS[iMiddle_IndexXSS]) / 2

    return float(fMedianXSS)


def main():
    """Collect sales input and display real estate sales analytics."""

#   Create an empty list for all entered property sales values
    fSales_PricesXSS = []

#   Repeatedly collect sales values until the user chooses to stop with y/n prompt
    while True:

#       Get one valid sales price from the user
        fSales_PriceXSS = get_FloatInput("Enter property sales value: ")

#       Add the valid sales price to the list
        fSales_PricesXSS.append(fSales_PriceXSS)
#            (Plural        /        Singular)

#       Ask whether the user wants to enter another value
#       Inner loop forces the user to enter only 'Y', 'y', 'N', or 'n'
        while True:
            sAnother_ValueXSS = input("Enter another value Y or N: ")

#           If the user wants to continue, break out of the inner loop
#           'break' returns to the outer loop so another price can be entered
            if sAnother_ValueXSS in ("y","Y"):
                break

#           If the user is done entering values, display results
            if sAnother_ValueXSS in ("n","N"):
#                               ("in")->asks: is the input one of those values 'n' or 'N'
#                               if condition True, sort the list in ascending
#                               order for accurate median calculation and display

#           (if strAnotherValueXSS == "n" or strAnotherValueXSS == "N":) is the same thing,
#            i just decided to go with the cleaner version

                fSales_PricesXSS.sort()
#               Display header for sorted sales
                print("\nSorted Sales Values:")
                print("_"*20)

#               for loop to loop through each sales value in sorted list
#               Display each sales value as currency with commas and 2 decimal positions
                iProperty_NumberXSS = 1
                for fSorted_Sales_PriceXSS in fSales_PricesXSS:
                    print(f"Property {iProperty_NumberXSS}: ${fSorted_Sales_PriceXSS:,.2f}")
                    iProperty_NumberXSS += 1

#               Finds smallest sales value
                fMinimum_SalesXSS = min(fSales_PricesXSS)

#               Finds largest sales value
                fMaximum_SalesXSS = max(fSales_PricesXSS)

#               Sum of all values
                fTotal_SalesXSS = sum(fSales_PricesXSS)

#               Calculates average sales value
                fAverage_SalesXSS = fTotal_SalesXSS / len(fSales_PricesXSS)

#               Calls median function to find middle value
                fMedian_SalesXSS = get_Median(fSales_PricesXSS)

#               Commission is 3% based on total sales
                fCommissionXSS = fTotal_SalesXSS * 0.03

#               Display the calculated results in currency format
                print(f"\n{'Minimum:':<11} ${fMinimum_SalesXSS:,.2f}")
                print(f"{'Maximum:':<11} ${fMaximum_SalesXSS:,.2f}")
                print(f"{'Total:':<11} ${fTotal_SalesXSS:,.2f}")
                print(f"{'Average:':<11} ${fAverage_SalesXSS:,.2f}")
                print(f"{'Median:':<12}${fMedian_SalesXSS:,.2f}")
                print(f"{'Commission:':<11} ${fCommissionXSS:,.2f}")

#               Terminate program after results are displayed
                return

#           If the user enters anything other than Y/y/N/n,
#           show error message and ask again
            else:
                print("Error: Enter Y, y, N, or n.")


#Executes program
main()
