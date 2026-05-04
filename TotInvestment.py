sto_price={
    "APPLE":250,
    "GRAPE":70,
    "POMOGRANATE":260,
    "BANANA":120,
    "MANGOE":180,
    "SAPOTA":130,
    "ORANGE":140
}
tot_investment=0

n=int(input("Enter number of different type of fruits want to take from fruit stock: "))

for i in range(n):
    sto_name=input("Enter stock name: ").upper()
    qnty=int(input("Enter quantity in kg(Kilogram)/s or Dozen/s: "))
    
    if sto_name in sto_price:
        pri=sto_price[sto_name]
        investment=pri*qnty
        tot_investment+=investment

        print(f"{sto_name} cost={investment}")
    
    else:
        print(f"{sto_name} not present!")

if tot_investment!=0:
    print("Total Purchased/Investment done: ",tot_investment)
else:
    print("Not purchased/ Invested. Since items not present in stock, Sorry!")

    