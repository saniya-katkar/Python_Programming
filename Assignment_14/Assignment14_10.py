#####################################################################################
#
# Function : Maximum
# Description : To accept three numbers and return the maximum number
# Input : Integer, Integer, Integer
# Output : Boolean
# Author : Saniya Sopan Katkar
# Date : 28/12/2026
#
#####################################################################################

Maximum = lambda No1, No2, No3 : No1 if (No1 > No2) and (No1 > No3) else No2 if (No2 > No3) else No3
    

def main():
    Result = 0
    Num1 = int (input("Enter first number :"))
    Num2 = int (input("Enter second number :"))
    Num3 = int (input("Enter third number :"))
    
    Result = Maximum(Num1, Num2, Num3)

    print("Maximum number is : ",Result)
   

if __name__ == "__main__":
    main()
