import sys

#.Name: Xavier Smit
#.Assignment: Grade Analyzer
#.Reflection: I liked how I had to check , double check and triple check my logical statements to ensure I get the
#.correct letter grade , I also adjusted the code from the sample as it still continued to ask if you would like to
#.drop the lowest grade AFTER entering a zero/negative value. Makes more sense to terminate program after entering a 0
#.or negative value.
#.I did struggle a little with figuring out the lowest value without using .min() , but with collaboration and some
#.research (using only what we have gone over thus far) I found a simple way of getting your lowest value with
#.nested logic to check if every input given at iTest score input prompt is less or equal to '0'. if any iTest score is
#.0 or less ... print('Test scores must be greater than zero : ') & and terminates program before asked to drop the
#.lowest grade with sys.exit() .Restart program and try again
#.I now know how to check my own grade average
#.I now know how to use an alternate way of finding the lowest value, using (3)'if' logical statements instead if .min()
#.I learned how to use import sys to access system-level functionality like terminating a program.

#.<variable>
sNameXS=input('Name of person we are calculating the grades for:')

#.(Variables)
iTest1XS = int(input('Test 1: '))
iTest2XS = int(input('Test 2: '))
iTest3XS = int(input('Test 3: '))
iTest4XS = int(input('Test 4: '))

if iTest1XS <= 0:
    print('Test scores must be greater than zero : ')
    sys.exit()
else:
    if iTest2XS <= 0:
        print('Test scores must be greater than zero : ')
        sys.exit()
    else:
        if iTest3XS <= 0:
            print('Test scores must be greater than zero : ')
            sys.exit()
        else:
            if iTest4XS <= 0:
                print('Test scores must be greater than zero : ')
                sys.exit()                                             #sys.exit(0)Terminates the program
            else:
                pass
            #pass is a null operator is just a placeholder to do nothing if every condition is met
            #cannot leave else statement empty it will cause indentation error

#.Total of all four test scores
#.<variable>
iTotalXS=(iTest1XS+iTest2XS+iTest3XS+iTest4XS)

#.iLowest = to determine what the lowest value is using logical arguments to see if the first value is less that the
#.next value , if True - assigns new lowest value to iLowest

#.<variable>
iLowestXS = iTest1XS

#.<variables>
if iTest2XS < iLowestXS:
    iLowestXS = iTest2XS
if iTest3XS < iLowestXS:
    iLowestXS = iTest3XS
if iTest4XS < iLowestXS:                
    iLowestXS = iTest4XS

#.Determine what score would be without the lowest grade
#.<variable>
iLowest_Score_TotalXS=(iTest1XS+iTest2XS+iTest3XS+iTest4XS)-iLowestXS

#.Calc. for average with ALL test scores
#.<variable>
iAvg=iTotalXS /4

#.Calc for average WITHOUT the lowest test score
#.<variable>
iDrop_AvgXS=iLowest_Score_TotalXS /3

#.Prompt user if they would like to drop the lowest grade ?
#.<variable>
sDropXS=input('Would you like to drop the lowest grade ? (Y/N)').upper()
                                                          #.upper() ensures uppercase as input if lowercase is received
#.logical statements for prompt at (Y/N)
#.if sDrop = 'Y'(yes) . Check to see if average after calculation (iDrop_Avg) is equal to or greater than "value"(which
#.will determine which letter grade is assigned)

#.ALL LETTER GRADES AND NUMERIC SCORE VALUES CONCERNING LETTER GRADES <CONSTANTS>
                            # e.g. greater than > 97.0 (constant) = A+ (constant)

if sDropXS =='Y':
    print(f'{sNameXS} test average is: {iDrop_AvgXS:.1f}')
    if iDrop_AvgXS >= 97.0:
        print('Letter grade for the test is : A+')
    elif iDrop_AvgXS >= 94:
        print('Letter grade for the test is : A')
    elif iDrop_AvgXS >= 90:
        print('Letter grade for the test is : A-')
    elif iDrop_AvgXS >= 87:
        print('Letter grade for the test is : B+')
    elif iDrop_AvgXS >= 84:
        print('Letter grade for the test is : B')
    elif iDrop_AvgXS >= 80:
        print('Letter grade for the test is : B-')
    elif iDrop_AvgXS >= 77:
        print('Letter grade for the test is : C+')
    elif iDrop_AvgXS >= 74:
        print('Letter grade for the test is : C')
    elif iDrop_AvgXS >= 70:
        print('Letter grade for the test is : C-')
    elif iDrop_AvgXS >= 67:
        print('Letter grade for the test is : D+')
    elif iDrop_AvgXS >= 64:
        print('Letter grade for the test is : D')
    elif iDrop_AvgXS >= 60:
        print('Letter grade for the test is : D-')
    else:                                            #.else condition here to print 'F' whenever score goes below 60
        print('Letter grade for the test is : F')
#.Output letter grade corresponding to appropriate score average

#.if sDrop = 'N'(no) . Check to see if average after calculation (iAvg_Avg) is equal to or greater than "value"(which
#.will determine which letter grade is assigned)

elif sDropXS =='N':
    print(f'{sNameXS} test average is: {iAvg:.1f}')
    if iAvg >= 97.0:
        print('Letter grade for the test is : A+')
    elif iAvg >= 94:
        print('Letter grade for the test is : A')
    elif iAvg >=  90:
        print('Letter grade for the test is : A-')
    elif iAvg >=  87:
        print('Letter grade for the test is : B+')
    elif iAvg >= 84:
        print('Letter grade for the test is : B')
    elif iAvg >=  80:
        print('Letter grade for the test is : B-')
    elif iAvg >=  77:
        print('Letter grade for the test is : C+')
    elif iAvg >=  74:
        print('Letter grade for the test is : C')
    elif iAvg >=  70:
        print('Letter grade for the test is : C-')
    elif iAvg >=  67:
        print('Letter grade for the test is : D+')
    elif iAvg >=  64:
        print('Letter grade for the test is : D')
    elif iAvg >=  60:
        print('Letter grade for the test is : D-')
    else:
        print('Letter grade for the test is : F')
#.Else here to print 'F' whenever score goes below 60
#.Output letter grade corresponding to appropriate score average

#.Else statement here if neither Y nor N is entered at prompt(Enter either a Y or N to drop the lowest grade)
else:
    print('Enter either a Y or N to drop the lowest grade')
    print('DONE')
    sys.exit()