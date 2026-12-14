# Assignment 1- Calculator
#------------------------------------------------
Number1= int(input("Enter First Number"))
Number2= int(input("Enter Second Number"))
Operation=input("Choose Operation+,*,-,/,%,//")
#print(Operation)

if Operation in ("%","/","//") and Number2==0:
    print ("cannot divide by 0")
elif Operation==("+"):
    add=(Number1+Number2)
    print (add)
elif Operation==("-"):
    sub=(Number1-Number2)
    print(sub)
elif Operation==("*"):
    multi=(Number1*Number2)
    print(multi)
elif Operation==("%"):
    mod=(Number1%Number2)
    print(mod)
elif Operation==("/"):
    division=(Number1/Number2)
    print(division)
elif Operation==("//"):
    floordivision=(Number1//Number2)
    print(floordivision)
else:
    print ("Invalid Operation")


# Assignement-2 Number Sequencing
#------------------------------------------------

number=int(input("Enter a number"))
for i in range (1,number,+1):
    for j in range (i,0,-1):
        print(j,end=" ")
    print()


