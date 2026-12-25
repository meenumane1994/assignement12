def addition(no1,no2):
    result=0
    result=no1+no2
    return result

def substraction(no1,no2):
    result=0
    result=no1-no2
    return result

def Mul(no1,no2):
    result=0
    result=no1*no2
    return result

def Div(no1,no2):
    result=0
    result=no1/no2
    return result

def main():
    value1=int(input("enter one no "))
    value2=int(input("enter second no "))


    add=addition(value1,value2)
    sub=substraction(value1,value2)
    mul=Mul(value1,value2)
    div=Div(value1,value2)

    print("addition is",add)
    print("Substraction is",sub)
    print("Multiplication is",mul)
    print("Division is",div)



if __name__=="__main__":# starter
    main()# executsion srarts from here


    '''
    enter one no 1
enter second no 2
addition is 3
Substraction is -1
Multiplication is 2
Division is 0.5'''