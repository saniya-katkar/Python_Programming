#####################################################################################
#
# Function : OddNumber
# Description : To accept a number and return true if the number is odd
# Input : Integer
# Output : Boolean
# Author : Saniya Sopan Katkar
# Date : 28/12/2026
#
#####################################################################################

OddNumber = lambda No : (No % 2) != 0
    

def main():
    Result = 0
    Num = int (input("Enter first number :"))
    
    Result = OddNumber(Num)

    print(Result)


if __name__ == "__main__":
    main()
