import pandas as pd

data = pd.read_csv("../dataset/sample_data.csv")

data["profit"] = data["price"] - data["unit_cost"]

print(data)
