import requests
import pandas as pd

# Paste your raw GitHub link here
url = "https://raw.githubusercontent.com/ngugiauraa/python-week9-assignment/refs/heads/main/employees.json"

# Get the data from GitHub
response = requests.get(url)
data = response.json()

# Check if it was successful
if response.status_code == 200:
    print("✅ Success! Data fetched successfully.")
else:
    print(f"❌ Failed to get data. Status code: {response.status_code}")
    print("Please check your URL")

# Convert to DataFrame
df = pd.DataFrame(data)

# Show some data
print(df.head())

# Save as CSV file
df.to_csv("employees_data.csv", index=False)

print("✅Data saved successfully as employees_data.csv")

# ================================================================================================

import requests
import pandas as pd

# ==================== 1. PRODUCTS ENDPOINT ====================

print("1. Fetching Products Data...")

# Send request to the products API
response1 = requests.get("https://dummyjson.com/products")

# Check if the request was successful
if response1.status_code == 200:
    # Convert the response to JSON format
    products_data = response1.json()
    
    # Convert the products list into a DataFrame
    products_df = pd.DataFrame(products_data['products'])
    
    print(f"✅ Successfully loaded {len(products_df)} products")
    
    # Show first 5 rows to check the data
    print("\nFirst 5 products:")
    print(products_df.head())
    
    # Save to CSV file
    products_df.to_csv("products_data.csv", index=False)
    print("✅ Products data saved as 'products_data.csv'\n")
    
else:
    print("❌ Failed to fetch products data")


# ==================== 2. CARTS ENDPOINT ====================

print("2. Fetching Carts Data...")

# Send request to the carts API
response2 = requests.get("https://dummyjson.com/carts")

# Check if the request was successful
if response2.status_code == 200:
    # Convert the response to JSON format
    carts_data = response2.json()
    
    # Convert the carts list into a DataFrame
    carts_df = pd.DataFrame(carts_data['carts'])
    
    print(f"✅ Successfully loaded {len(carts_df)} carts")
    
    # Show first 5 rows
    print("\nFirst 5 carts:")
    print(carts_df.head())
    
    # Save to CSV file
    carts_df.to_csv("carts_data.csv", index=False)
    print("✅ Carts data saved as 'carts_data.csv'")
    
else:
    print("❌ Failed to fetch carts data")