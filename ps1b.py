annual_salary = float(input("enter the annual salary:"))
portion_saved = float(input("enter the percent of your salary to save, as a decimal:"))
dream_house = float(input("enter the dream house salary:"))
semi_raise = float(input("enter the semi_annual raise,as a decimal:"))
down_payment = 0.25*dream_house
months = 0
annual_return = 0.04
initial_savings = 0
while initial_savings <= down_payment:
    monthly_salary = annual_salary/12
    initial_savings+= initial_savings*(annual_return/12)
    initial_savings+= monthly_salary*portion_saved
    months+= 1
    if  months%6 == 0:
        annual_salary+= annual_salary*(semi_raise)
print(f"Number of months:{months}")