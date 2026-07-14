#7
#a
products = [{"name": "laptop", "price": 50000, "category": "electronics", "quantity": 5},
            {"name": "phone", "price": 20000, "category": "electronics", "quantity": 10},
            {"name": "shirt", "price": 1000, "category": "clothing", "quantity": 20},
            {"name": "jeans", "price": 2000, "category": "clothing", "quantity": 15},
            {"name": "book", "price": 500, "category": "books", "quantity": 30}]

#b
def low_stock(products,threshold=5):
    for i in products:
        if i["quantity"]<threshold:
            yield i
print(list(low_stock(products)))
for i in low_stock(products):
    print(i)

#c
def expensive_items(products,min_price= 1000):
    for i in products:
        if i["price"]>min_price:
            yield i

print(list(expensive_items(products)))
for i in expensive_items(products):
    print(i)

