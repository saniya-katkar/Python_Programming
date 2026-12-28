#####################################################################################
#
# Function : EvenNumber
# Description : To accept a number and return true if the number is even
# Input : Integer
# Output : Boolean
# Author : Saniya Sopan Katkar
# Date : 28/12/2026
#
#####################################################################################


EvenNumber = lambda No : (No % 2) == 0
    

def main():
    Result = 0
    Num = int (input("Enter first number :"))
    
    Result = EvenNumber(Num)

    print(Result)


if __name__ == "__main__":
    main()
