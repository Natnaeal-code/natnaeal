#TeleBirr Tip Calculator

#Variables
bill_total=1200#ETB
people=4

#Function
def split_bill(total,people,tip_rate=0.10):
    total_with_tip =total + (total *tip_rate)
    return total_with_tip / people
#Calculate each person's share
share = split_bill(bill_total,people)

#List of friends
friends=["Abel","Hana","Samuel","Liya"]

#print each person's share
for friend in friends:
    print(f"{friend}should pay{share:2f}ETB")