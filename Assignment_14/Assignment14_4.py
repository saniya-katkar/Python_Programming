#####################################################################################
#
# Function : Minimum 
# Description : To accept two numbers and return the Minimum number
# Input : Integer, Integer
# Output : Boolean
# Author : Saniya Sopan Katkar
# Date : 28/12/2026
#
#####################################################################################


Minimum = lambda No1, No2 : No1 < No2
    

def main():
    Result = 0
    Num1 = int (input("Enter first number :"))
    Num2 = int (input("Enter second number :"))
    
    Result = Minimum(Num1, Num2)

    if(Result == True):
        print("Minimum number is : ",Num1)
    else:
        print("Minimum number is : ",Num2)


if __name__ == "__main__":
    main()
