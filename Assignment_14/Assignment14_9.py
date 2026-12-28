#####################################################################################
#
# Function : Multiplication
# Description : To accept two numbers and return their Multiplication
# Input : Integer, Integer
# Output : Integer
# Author : Saniya Sopan Katkar
# Date : 28/12/2026
#
#####################################################################################


Multiplication = lambda No1, No2 : No1 * No2
    
def main():
    Result = 0
    Num1 = int (input("Enter first number :"))
    Num2 = int (input("Enter second number :"))
    
    Result = Multiplication(Num1, Num2)

    print("Multiplication is : ",Result)


if __name__ == "__main__":
    main()
