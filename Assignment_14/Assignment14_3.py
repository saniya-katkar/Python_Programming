#####################################################################################
#
# Function : Maximum 
# Description : To accept two numbers and return the maximum number
# Input : Integer, Integer
# Output : Boolean
# Author : Saniya Sopan Katkar
# Date : 28/12/2026
#
#####################################################################################


Maximum = lambda No1, No2 : No1 > No2
    

def main():
    Result = 0
    Num1 = int (input("Enter first number :"))
    Num2 = int (input("Enter second number :"))
    
    Result = Maximum(Num1, Num2)

    if(Result == True):
        print("Maximum number is : ",Num1)
    else:
        print("Maximum number is : ",Num2)


if __name__ == "__main__":
    main()
