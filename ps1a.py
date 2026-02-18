annual_salary = int(input("enter the annual salary:"))
portion_saved = float(input("enter the percent of yoursalary to save,as a decimal:"))
dream_house   = int(input("enter the dream house cost:"))
monthly_salary = annual_salary/12
down_payment = 0.25*(dream_house)
initial_saving=0
annual_return = 0.04
months = 0
while initial_saving<down_payment:
    initial_saving+= initial_saving*(annual_return/12)
    initial_saving+= monthly_salary*portion_saved
    months +=1
print(f"Number of months:{months}")