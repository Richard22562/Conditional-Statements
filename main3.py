buying_price=int(input("Buying Price:"))
selling_price=int(input("Selling Price:"))
profit=selling_price-buying_price
loss=selling_price-buying_price

if buying_price>selling_price:
    print(f"{loss}:")
else:
    print(f"{profit}:")
