amount = int(input("Order amount: "))
distance = int(input("Distance (km): "))

delivery = 1000

if amount > 15000:
    delivery = 0
else:
    if distance > 5:
        delivery += (distance - 5) * 200

print("Delivery cost:", delivery)