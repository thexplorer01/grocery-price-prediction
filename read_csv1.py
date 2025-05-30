import pandas as pd

# Read the updated CSV file
data = pd.read_csv("groceries.csv")

# Show the data
print("Grocery Data:")
print(data)

# Predict next week's price (basic prediction)
# Logic: Average the last two weeks + trend
data['Predicted_Price_Week4'] = data[['Price_Week2', 'Price_Week3']].mean(axis=1) + (data['Price_Week3'] - data['Price_Week2'])

# Show predicted prices
print("\nWith Predicted Price for Week 4:")
print(data[['Item', 'Predicted_Price_Week4']])
  


import pandas as pd
import matplotlib.pyplot as plt

# Read the data
data = pd.read_csv("groceries.csv")

# Predict Week 4 price
data['Predicted_Price_Week4'] = data[['Price_Week2', 'Price_Week3']].mean(axis=1) + (data['Price_Week3'] - data['Price_Week2'])

# Print data
print("\nWith Predicted Price for Week 4:")
print(data[['Item', 'Predicted_Price_Week4']])

# Plotting
items = data['Item']
prices = [data['Price_Week1'], data['Price_Week2'], data['Price_Week3'], data['Predicted_Price_Week4']]
weeks = ['Week 1', 'Week 2', 'Week 3', 'Predicted Week 4']

for i, item in enumerate(items):
    item_prices = [p[i] for p in prices]
    plt.plot(weeks, item_prices, marker='o', label=item)

plt.title('Grocery Price Prediction')
plt.xlabel('Weeks')
plt.ylabel('Price')
plt.legend()
plt.show()
