import pandas as pd

import random

from faker import Faker

import os

fake=Faker()

os.makedirs("../data/raw",exist_ok=True)

products=[

"Laptop",

"Phone",

"Tablet",

"Keyboard",

"Mouse",

"Monitor"

]

cities=[

"Delhi",

"Mumbai",

"Kolkata",

"Bangalore",

"Hyderabad"

]

records=[]

for i in range(10000):

    quantity=random.randint(1,5)

    price=random.randint(5000,100000)

    records.append({

        "CustomerID":i+1,

        "CustomerName":fake.name(),

        "City":random.choice(cities),

        "Product":random.choice(products),

        "Quantity":quantity,

        "Price":price,

        "Sales":quantity*price

    })

df=pd.DataFrame(records)

df.to_csv("../data/raw/customer_sales.csv",index=False)

print(df.head())

print("\nDataset Generated Successfully")
hjb