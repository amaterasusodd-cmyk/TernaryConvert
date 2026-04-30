from collections import deque
def DecimalToTernary(num):
    # Converts an integer into balanced ternary.
    # NOTE: Cannot do decimals, due to how they repeat,
    # ex: 1/3 = 0.3333333333333333333333333333333333333333...

    # First need to convert to normal ternary, then we can convert to balanced ternary
    ls=deque([])
    while num>0:
        valtoadd=num%3
        num=num//3
        ls.appendleft(valtoadd)

    # convert to balanced ternary
    # FORMULA: read right to left
    # keep 0 and 1
    # 2 is replaced with -1, and 1 is added to next digit on left
    # while 2 in ls:
    for item in reversed(range(len(ls))):
        if ls[item]==3:
            ls[item]=0
            if item>0:
                ls[item-1]+=1
            else:
                ls.appendleft(1)
        if ls[item]==2:
            ls[item]=-1
            if item>0:
                ls[item-1]+=1
            else:
                ls.appendleft(1)
    return list(ls)


def TernarytoDecimal(ls1,ls2):
    # Converts two lists containing the full ternary value into decimal
    # FORMAT: [digit1,digit2,digit3],[decimal1,decimal2,decimal3]
    # EXAMPLE: [-1,0,1],[1] = -7 2/3

    placeval=3**(len(ls1)-1)
    finalvalue=0
    # Convert and add each digit to the final value
    for item in ls1:
        finalvalue+=item*placeval
        placeval/=3
    # If a second list exists, convert and add each decimal digit
    if len(ls2)>0:
        placeval=1/3
        for item in ls2:
            finalvalue+=item*placeval
            placeval/=3
    return finalvalue
    
    

def main():
    print("Would you like to convert from Decimal to Ternary, or Ternary to Decimal?")
    print("1 = Decimal to Ternary")
    print("2 = Ternary to Decimal")
    choice=int(input("Please make your choice: "))
    if choice==1:
        num=int(input("Please enter your number: "))
        print(DecimalToTernary(num))
        return
    if choice==2:
        ls1=[]
        choice=0
        while True:
            choice=int(input("Please add the next number. Enter anything else to quit: "))
            if choice!=-1 and choice!=0 and choice!=1:
                print("Would you like to add decimal places?")
                print("0 = NO")
                print("1 = YES")
                choice=int(input("Please make your choice: "))
                if choice==1:
                    ls2=[]
                    while True:
                        choice=int(input("Please add the next number. Enter anything else to quit: "))
                        if choice==-1 or choice==0 or choice==1:
                            ls2.append(choice)
                        else:
                            print(TernarytoDecimal(ls1,ls2))
                            return
                else:
                    print(TernarytoDecimal(ls1,[]))
                    return
            else:
                ls1.append(choice)

main()