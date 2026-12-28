#####################################################################################
#
# Function : Divisibility
# Description : To accept a number and return true if the number is divisible by 5
# Input : Integer
# Output : Boolean
# Author : Saniya Sopan Katkar
# Date : 28/12/2026
#
#####################################################################################

Divisibility = lambda No : (No % 5) == 0
    

def main():
    Result = 0
    Num = int (input("Enter first number :"))
    
    Result = Divisibility(Num)

    print(Result)


if __name__ == "__main__":
    main()
