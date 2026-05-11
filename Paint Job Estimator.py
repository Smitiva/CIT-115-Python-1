#.NAME:Xavier Smit
#.ASSIGNMENT:Paint Estimator
#.REFLECTION: I enjoyed working on this assignment as it applies to real life in more than just
#>estimating surface area and cost for painting a wall, you could apply the same logic to how much water
#>is needed to fill a pool.

#1.I found it confusing at first how data is called between functions. I initially tried to access variables \
#>like fWallSquareFeetXSS from inside other functions without passing them as parameters. Understanding scope ,
#>and that values must be passed explicitly helped me tweak my code to avoid bugs.

#.Functions should be used as you could use one block of code multiple times without retyping it.
#.Functions are also great as you don't need to understand how it does something, just what it does eg. print()

import math

def getFloatInput(sPromptXSS):

#Prompt until the user enters a valid positive, non-zero float.
    while True:
        try:
            fValueXSS = float(input(sPromptXSS))
            if fValueXSS <= 0:
                print("Error: enter a positive, non-zero number.") #.displays if negative numeral is entered
            else:
                return fValueXSS
        except ValueError:
            print("Error: numeric input is required.") #.displays if anything other than numerals is entered


def getGallonsOfPaint(fWallSquareFeetXSS, fFeetPerGallonXSS):

#Return the whole number of gallons needed, rounded up.
    return math.ceil(fWallSquareFeetXSS / fFeetPerGallonXSS)


def getLaborHours(fLaborHoursPerGallonXSS, iTotalGallonsXSS):

#Return the labor hours needed for the job.
    return fLaborHoursPerGallonXSS * iTotalGallonsXSS


def getLaborCost(fTotalLaborHoursXSS, fLaborChargePerHourXSS):

#Return the labor cost for the job.
    return fTotalLaborHoursXSS * fLaborChargePerHourXSS


def getPaintCost(iTotalGallonsXSS, fPaintPriceXSS):

#Return the paint cost for the job.
    return iTotalGallonsXSS * fPaintPriceXSS


def getSalesTax(sStateXSS):

#Return the sales tax rate based on the state abbreviation.

    sStateXSS = sStateXSS.strip().upper()  # Normalize input
    TAX_RATES = {
        "CT": 0.06,
        "MA": 0.0625,
        "ME": 0.085,
        "NH": 0.0,
        "RI": 0.07,
        "VT": 0.06
    }
    return TAX_RATES.get(sStateXSS, 0.0)  # Default to 0.0 if state not found

#All parameters with work details and costs
def showCostEstimate(sCustomerLastNameXSS, sStateXSS, fWallSquareFeetXSS,
                       fPaintPriceXSS, fFeetPerGallonXSS,
                       fLaborHoursPerGallonXSS, fLaborChargePerHourXSS,
                       iTotalGallonsXSS, fTotalLaborHoursXSS, fPaintCostXSS,
                       fLaborCostXSS, fTaxRateXSS, fSalesTaxAmountXSS, fTotalCostXSS):

    sFileNameXSS = sCustomerLastNameXSS + "_PaintJob_Output.txt"
    sOutputXSS = ""
    sOutputXSS += "Paint Job Estimate\n"
    sOutputXSS += "------------------\n"
    sOutputXSS += f"Customer Last Name: {sCustomerLastNameXSS}\n"
    sOutputXSS += f"State: {sStateXSS.upper()}\n"
    sOutputXSS += f"Wall Square Feet: {fWallSquareFeetXSS:.2f}\n"
    sOutputXSS += f"Paint Price: ${fPaintPriceXSS:.2f}\n"
    sOutputXSS += f"Feet per Gallon: {fFeetPerGallonXSS:.2f}\n"
    sOutputXSS += f"Labor Hours per Gallon: {fLaborHoursPerGallonXSS:.2f}\n"
    sOutputXSS += f"Labor Charge per Hour: ${fLaborChargePerHourXSS:.2f}\n"
    sOutputXSS += f"Total Gallons: {iTotalGallonsXSS}\n"
    sOutputXSS += f"Total Labor Hours: {fTotalLaborHoursXSS:.2f}\n"
    sOutputXSS += f"Paint Cost: ${fPaintCostXSS:.2f}\n"
    sOutputXSS += f"Labor Cost: ${fLaborCostXSS:.2f}\n"
    sOutputXSS += f"Tax Rate: {fTaxRateXSS:.4f}\n"
    sOutputXSS += f"Sales Tax: ${fSalesTaxAmountXSS:.2f}\n"
    sOutputXSS += f"Total Cost: ${fTotalCostXSS:.2f}\n"
    sOutputXSS += "------------------\n"
#Display the full estimate and write the same output to a .txt file.

    print()
    print(sOutputXSS)

    with open(sFileNameXSS, "w") as OutputFileXSS:
        OutputFileXSS.write(sOutputXSS)

    print(f"Output file created: {sFileNameXSS}")
    OutputFileXSS.close()

def main():

    """Run the paint kob estimator program.
        Gathers user input , performs all calculations and print results to screen"""

#input prompts:
    fWallSquareFeetXSS = getFloatInput("Enter square feet of wall: ")
#Prompt for size of wall

    fPaintPriceXSS = getFloatInput("Enter paint price: ")
#Prompt for price of paint

    fFeetPerGallonXSS = getFloatInput("Enter feet per gallon of paint: ")
#Prompt for amount of coverage per gallon

    fLaborHoursPerGallonXSS = getFloatInput("Enter labor hours per gallon: ")
#Prompt for amount of time spent working per gallon

    fLaborChargePerHourXSS = getFloatInput("Enter painting labor charge per hour: ")
#Prompt for "$" per hour

    sStateXSS = input("Enter the state of the job: ").strip()
#Prompt for state for correct tax rate

    sCustomerLastNameXSS = input("Enter the customer's last name: ").strip()
#Prompt for last name of costumer

    #All variables needed for calculations
    iTotal_GallonsXSS = getGallonsOfPaint(fWallSquareFeetXSS, fFeetPerGallonXSS)
    fTotalLaborHoursXSS = getLaborHours(fLaborHoursPerGallonXSS,iTotal_GallonsXSS)
    fLaborCostXSS = getLaborCost(fTotalLaborHoursXSS, fLaborChargePerHourXSS)
    fPaintCostXSS = getPaintCost(iTotal_GallonsXSS, fPaintPriceXSS)
    TAX_RATES = getSalesTax(sStateXSS)

#Final cost calculations
    fSubTotalXSS = fPaintCostXSS + fLaborCostXSS
    fSalesTaxAmountXSS = fSubTotalXSS * TAX_RATES
    fTotalCostXSS = fSubTotalXSS + fSalesTaxAmountXSS

#Prints results to screen and saves to output .txt file

    showCostEstimate(
        sCustomerLastNameXSS,
        sStateXSS,
        fWallSquareFeetXSS,
        fPaintPriceXSS,
        fFeetPerGallonXSS,
        fLaborHoursPerGallonXSS,
        fLaborChargePerHourXSS,
        iTotal_GallonsXSS,
        fTotalLaborHoursXSS,
        fPaintCostXSS,
        fLaborCostXSS,
        TAX_RATES,
        fSalesTaxAmountXSS,
        fTotalCostXSS)


# Runs the program
main()