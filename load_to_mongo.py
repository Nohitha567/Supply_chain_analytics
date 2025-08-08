import pandas as pd
from pymongo import MongoClient


# 1. Connect to local MongoDB
MONGODB_URI="mongodb+srv://nohithachede:Feiehy6ZiFrFdtHU@cluster1.cihjn0w.mongodb.net/"


client = MongoClient(MONGODB_URI)
db = client["supply_chain_analytics"]
collection = db["sales_data"]

# 2. Load CSV
df = pd.read_csv("supply_chain_data.csv")
data = df.to_dict(orient="records")

# 3. Insert into MongoDB
collection.delete_many({})  # Clear old data if any
collection.insert_many(data)

print("✅ Data loaded successfully into MongoDB!")
