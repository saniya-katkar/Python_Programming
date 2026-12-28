
LString = lambda no : len(no) > 5 

def main():

    Data = ['a','saniya','sujal','radhakrishna','moon']

    fData = list(filter(LString,Data))

    print(fData)


if __name__ == "__main__":
    main()
