import csv
import os

# Enter the Project Name
def projectName():
    pNameList = []
    print("Please write project names")
    for i in range(0, 3):  # will print 3 times
        name = input("Enter project name: ")
        pNameList.append(name)
    return pNameList

# Write data for all the projects and the years
def p1():
    year0List = []
    year1List = []
    year2List = []
    year3List = []
    lYearList = []
    
    totalPV = 0  # Net Present Value Total
    print("\n")
    print("Project 1 Data")

    # year 0
    print ("Year 0")
    try: # used to check if the input is a number
        firstNCF = float(input("Enter initial outay: ")) # First Net cash flow
    except ValueError:
            print ("Can only write numbers")
            print ("Please run the program again")
            exit() # will exit program if input is a not a number

    firstNCF = round(firstNCF, 2) # round to 2 decimal places
    year0List.extend([0, "", "", firstNCF, 1.00, firstNCF]) # list will show this in excel file
    
    # year 1 - 3
    for i in range(1, 4):
        print("Year", i)
        try:
            cashIn = float(input("Enter Cash In: "))
            cashOut = float(input("Enter Cash Out: "))
        except ValueError:
            print ("Can only write numbers")
            print ("Please run the program again")
            exit() # will exit program if input is a not a number

        # rounding to 2 decmial places
        cashIn = round(cashIn, 2)
        cashOut = round(cashOut, 2)

        # Calculate net cash flow and present value for each year (1-3)
        if i == 1:
            NCF = cashIn - cashOut
            year1List.extend([1, cashIn, cashOut, NCF, 0.91]) # list will show this in excel file
            PV = NCF * 0.91 # PV = present value
            PV = round(PV, 2) # round to 2 decimal places
            totalPV = totalPV + PV # calculate total present value for all 3 yrs
            year1List.append(PV) # add the present value to a list for that yr
        elif i == 2:
            NCF = cashIn - cashOut
            year2List.extend([2, cashIn, cashOut, NCF, 0.83])
            PV = NCF * 0.83
            PV = round(PV, 2)
            totalPV = totalPV + PV
            year2List.append(PV)
        elif i == 3:
            NCF = cashIn - cashOut
            year3List.extend([3, cashIn, cashOut, NCF, 0.75])
            PV = NCF * 0.75
            PV = round(PV, 2)
            totalPV = totalPV + PV
            year3List.append(PV)

    # calculate the net present value for the project
    totalPV = totalPV - firstNCF # NPV = add all the present values - the first net cash flow num
    totalPV = round(totalPV, 2)
    lYearList.extend(["", "", "", "", "NPV= ", totalPV]) # last year will show this in excel file
    return year0List, year1List, year2List, year3List, lYearList

def p2():
    year0List = []
    year1List = []
    year2List = []
    year3List = []
    lYearList = []
    
    totalPV = 0
    print("\n")
    print("Project 2 Data")

    # year 0
    print("Year 0")
    try:
        firstNCF = float(input("Enter initial outay: "))
    except ValueError:
            print ("Can only write numbers")
            print ("Please run the program again")
            exit()

    firstNCF = round(firstNCF, 2)
    year0List.extend([0, "", "", firstNCF, 1.00, firstNCF])

    for i in range(1, 4):
        print("Year", i)
        try:
            cashIn = float(input("Enter Cash In: "))
            cashOut = float(input("Enter Cash Out: "))
        except ValueError:
            print ("Can only write numbers")
            print ("Please run the program again")
            exit()

        # rounding to 2 decmial places
        cashIn = round(cashIn, 2)
        cashOut = round(cashOut, 2)

        # Calculate net cash flow and present value for each year (1-3)
        if i == 1:
            NCF = cashIn - cashOut
            year1List.extend([1, cashIn, cashOut, NCF, 0.91])
            PV = NCF * 0.91
            PV = round(PV, 2)
            totalPV = totalPV + PV
            year1List.append(PV)
        elif i == 2:
            NCF = cashIn - cashOut
            year2List.extend([2, cashIn, cashOut, NCF, 0.83])
            PV = NCF * 0.83
            PV = round(PV, 2)
            totalPV = totalPV + PV
            year2List.append(PV)
        elif i == 3:
            NCF = cashIn - cashOut # Net cash flow
            year3List.extend([3, cashIn, cashOut, NCF, 0.75]) # 0.75 = Discount factor
            PV = NCF * 0.75
            PV = round(PV, 2)
            totalPV = totalPV + PV
            year3List.append(PV)

    totalPV = totalPV - firstNCF
    totalPV = round(totalPV, 2)
    lYearList.extend(["", "", "", "", "NPV= ", totalPV])
    return year0List, year1List, year2List, year3List, lYearList

def p3():
    year0List = []
    year1List = []
    year2List = []
    year3List = []
    lYearList = []

    totalPV = 0
    print("\n")
    print("Project 3 Data")

    # year 0
    print("Year 0")
    try:
        firstNCF = float(input("Enter initial outay: "))
    except ValueError:
            print ("Can only write numbers")
            print ("Please run the program again")
            exit()

    firstNCF = round(firstNCF, 2)
    year0List.extend([0, "", "", firstNCF, 1.00, firstNCF])

    for i in range(1, 4):
        print("Year", i)
        try:
            cashIn = float(input("Enter Cash In: "))
            cashOut = float(input("Enter Cash Out: "))
        except ValueError:
            print ("Can only write numbers")
            print ("Please run the program again")
            exit() 

        # rounding to 2 decmial places
        cashIn = round(cashIn, 2)
        cashOut = round(cashOut, 2)

        # Calculate net cash flow and present value for each year (1-3)
        if i == 1:
            NCF = cashIn - cashOut # Net cash flow
            year1List.extend([1, cashIn, cashOut, NCF, 0.91])
            PV = NCF * 0.91
            PV = round(PV, 2)
            totalPV = totalPV + PV
            year1List.append(PV)
        elif i == 2:
            NCF = cashIn - cashOut # Net cash flow
            year2List.extend([2, cashIn, cashOut, NCF, 0.83])
            PV = NCF * 0.82
            PV = round(PV, 2)
            totalPV = totalPV + PV
            year2List.append(PV)
        elif i == 3:
            NCF = cashIn - cashOut # Net cash flow
            year3List.extend([3, cashIn, cashOut, NCF, 0.75])
            PV = NCF * 0.75
            PV = round(PV, 2)
            totalPV = totalPV + PV
            year3List.append(PV)

    totalPV = totalPV - firstNCF # NPV = add all the present values - the first net cash flow num
    totalPV = round(totalPV, 2)
    lYearList.extend(["", "", "", "", "NPV= ", totalPV])
    return year0List, year1List, year2List, year3List, lYearList

def Csv():
    # Call function to enter names
    pNameList = projectName()

    # Call the functions to enter all the project data
    project1 = p1()
    project2 = p2()
    project3 = p3()

    # Header
    header = ["Year", "Cash In", "Cash Out", "Net Cash Flow", "Discount Factor", "Present Value"]

    # Add all other years into seperate rows
    with open('Evaluation_Project_Data.csv', 'w', newline='') as f: # open excel file
        writer = csv.writer(f)
        writer.writerow(["Project ", pNameList[0]]) # shows name of project
        writer.writerow(header) # shows header
        writer.writerows(project1)  # to write multiple rows of each project

        writer.writerow('')  # makes a empty row
        writer.writerow(["Project ", pNameList[1]])
        writer.writerow(header)
        writer.writerows(project2)

        writer.writerow('')
        writer.writerow(["Project ", pNameList[2]])
        writer.writerow(header)
        writer.writerows(project3)

    # Print all the NPV values
    maxList = []
    print ("\n")
    # Project 1:
    npvList1 = project1[-1]
    npv1 = npvList1[-1]
    maxList.append(npv1)
    print ("Project", pNameList[0], "Net Present Value is £{:,}".format(npv1))

    # Project 2:
    npvList2 = project2[-1]
    npv2 = npvList2[-1]
    maxList.append(npv2)
    print ("Project", pNameList[1], "Net Present Value is £{:,}".format(npv2))
    
    # Project 3:
    npvList3 = project3[-1]
    npv3 = npvList3[-1]
    maxList.append(npv3)
    print ("Project", pNameList[2], "Net Present Value is £{:,}".format(npv3))

    # Check and prints the highest Net Present Value
    maxNpv = max(maxList)
    print ("\n")

    if maxNpv == npv1:
        print ("Project", pNameList[0], "is the best option")
        print ("NPV = £{:,}".format(npv1))
    elif maxNpv == npv2:
        print ("Project", pNameList[1], "is the best option")
        print ("NPV = £{:,}".format(npv2))
    elif maxNpv == npv3:
        print ("Project", pNameList[2], "is the best option")
        print ("NPV = £{:,}".format(npv3))


Csv()
os.system("start EXCEL.EXE Evaluation_Project_Data") # opens the excel file after entering results
print ("For all data please check created CSV file")
