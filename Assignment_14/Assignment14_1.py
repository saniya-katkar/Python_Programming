#####################################################################################
#
# Function :Square
# Description : To accept a number and return the square of the number
# Input : Integer
# Output : Integer
# Author : Saniya Sopan Katkar
# Date : 28/12/2026
#
#####################################################################################


Square = lambda Num : Num * Num

def main():
    Result = 0
    Num = int (input("Enter the number :"))
    
    Result = Square(Num)

    print("Sqaure of the number is : ",Result)

if __name__ == "__main__":
    main()