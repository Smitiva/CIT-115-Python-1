#.Name: Xavier Smit
#.Assignment: Compounded Interest
#.Reflection: Math !! It was never my strongest characteristic but Prof. C`s story about his math struggles ,but passion
#.for programming really puts in into perspective , how one`s passion can sharpen and clear up a value of yourself that
#.you considered a flaw , excites me to see the different ways of learning through coding ! I liked how his story proved
#.itself through this assignment.

#.I struggled with not being able to get my formula to calculate properly , before I
#.remembered that any formula in () takes place before the regular order of operations is followed.
#I used "()" in my formula to insure the calculation in parentheses is done first before following the
#.   "order of operations" law which goes as follows :  first:
#.                                                           Parentheses.
#.                                                      second:
#.                                                           Exponents.
#.                                                      third:
#.                                                           Multiplication and Division .
#.                                                      forth:
#.                                                          Addition and Subtraction .

# I learned
#1.a better understanding of formatting , input and processing
#2.I learned how to make math easier to understand through basic understanding of arithmatic operators with typing
#.   code and putting it together in a manner that the computer can read/i can understand.
#3.I learned that time can have a significant impact on the amount , even small changes make a substantial difference.


#.get amount -> (get input from user) <variable>

iPXS = int(input("Enter the starting principal :"))

#.get interest rate ( will be calculated in decimal ) <variable>

fRXS = float(input("Enter the annual interest rate :"))/100

#.how many times per year does interest get compounded <variable>
#.e.g.( quarterly = 4 )(monthly = 12)(weekly =52) ecs..

iNXS = int(input("How many times per year is the interest compounded ?"))

#.how long will in be gaining interest <variable>

iTXS = int(input("For how many years will the account earn interest ?"))

#.formula to calculate compounded interest

compounded_Interest = iPXS * (1 + fRXS/iNXS ) ** (iNXS*iTXS)


sCi = compounded_Interest
print(f'At the end of {iTXS} years you will have ${sCi:,.2f}')