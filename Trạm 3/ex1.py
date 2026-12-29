def calculate_total(price, quantity,discount=0):
    raw_total= price * quantity
    final_total= raw_total * (1- discount/100)
    return final_total
bill_1= calculate_total(1000,5)
bill_2= calculate_total(150000,2,10)
print("Hóa đơn 1:" ,bill_1)
print("Hóa đơn 2:", bill_2)