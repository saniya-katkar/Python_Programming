#####################################################################################
#
# Function : Addition
# Description : To accept two numbers and return their addition
# Input : Integer, Integer
# Output : Integer
# Author : Saniya Sopan Katkar
# Date : 28/12/2026
#
#####################################################################################

Addition = lambda No1, No2 : No1 + No2
    

def main():
    Result = 0
    Num1 = int (input("Enter first number :"))
    Num2 = int (input("Enter second number :"))
    
    Result = Addition(Num1, Num2)

    print("Addition is : ",Result)


if __name__ == "__main__":
    main()
