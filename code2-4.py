# input statements
salary = float(input("Input Salary: $"))
numDependents = float(input("Input Number of Dependents: "))

# calculate taxes here
stateTax = 0.065 * salary
federalTax = .28 * salary
dependentDeduction = (salary * (numDependents * 0.025))
totalWithholding = stateTax  + federalTax + dependentDeduction
takeHomePay = salary - totalWithholding
# output statements
print("State Tax: $" + str(stateTax))
print("Federal Tax: $" + str(federalTax))
print("Dependents: $" + str(dependentDeduction))
print("Salary: $" + str(salary))
print("Take Home Pay: $" + str(takeHomePay))