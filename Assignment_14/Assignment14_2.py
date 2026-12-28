#####################################################################################
#
# Function :Cube
# Description : To accept a number and return the cube of the number
# Input : Integer
# Output : Integer
# Author : Saniya Sopan Katkar
# Date : 28/12/2026
#
#####################################################################################


Cube = lambda Num : Num * Num * Num

def main():
    Result = 0
    Num = int (input("Enter the number :"))
    
    Result = Cube(Num)

    print("Cube of the number is : ",Result)

if __name__ == "__main__":
    main()