#Name: Xavier Smit
#Assighnment: Interplanetary Weights
#Reflection:This was very insightful , to be able to figure out when the code works/prints.
            #I struggled with getting my values to print only two decimals, at first I had my "format specifier" (.2f)~
            #behind my print string output ('{:20}.format(Mercury*fWF).2f) <--LIKE THIS, forcing inconsistency's ~
            #in the formula's end result (e.g.999999999999971)
            #by moving my format specifier to the correct formatting brackets--> in this case the ,the brackets i ~
            #requested the format to be done('{:20.2f}'.format)in.
#It executed flawlessly

#.I Learned :

#1. I learned that details are very important. (learned how to print my output in neat column alignments)
#2. Computers are very dumb , in need of step-by-step instructions for a simple task (evaluate and reevaluate code)
#3. I learned that collaborating is way more valuable than i first thought.

#.I liked the progress i was making in the assignment , executing and adjusting what i have learned and seeing it
#.be executed in real time was something new to me and im excited to get to a point where i can actually read this~
#.language without referring back to notes / books or videos.
#.I am optimistically engaged

#covert values into floats (ALL CONSTANTS) because of~
#decimal values and need for more precise results

fMercury=float(0.38)
fVenus=float(0.91)
fMoon=float(0.0165)
fMars=float(0.38)
fJupiter=float(2.34)
fSaturn=float(0.93)
fUranus=float(0.92)
fNeptune=float(1.12)
fPluto=float(0.066)

#get users name

sNa = input("What is your name ?")                                                     #.Variable , String

#get users weight

fWF = float(input(f"Hello {sNa}. Please enter your weight in Lbs: "))                  #.Variable , Float
#.WF(Weight Factor)
#.fstring (call the variable"fWF")
#output weight on different planets
print(f"{sNa},here are your weights 'In Lbs' on other solar system's planets :")       #.fstring (call the variable"Na"
                                                                                       #.weight = (WF x Weight factor)
print("Weight on Mercury    :"'{:20.2f}'.format(fMercury*fWF))                         #.{:20.2f}:
print("Weight on Venus      :"'{:20.2f}'.format(fVenus*fWF))
print("Weight on Moon       :"'{:20.2f}'.format(fMoon*fWF))                            #.{:20} #left aligned within a
print("Weight on Mars       :"'{:20.2f}'.format(fMars*fWF))                            #.field of 20
print("Weight on Jupiter    :"'{:20.2f}'.format(fJupiter*fWF))
print("Weight on Saturn     :"'{:20.2f}'.format(fSaturn*fWF))
print("Weight on Uranus     :"'{:20.2f}'.format(fUranus*fWF))
print("Weight on Neptune    :"'{:20.2f}'.format(fNeptune*fWF))                         #.2f #make sure the value is printed/~
print("Weight on Pluto      :"'{:20.2f}'.format(fPluto*fWF))                           #.formatted in two decimal places
print("DONE!")