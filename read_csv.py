import pandas as pd
import matplotlib.pyplot as plt

# Read the CSV data
data = pd.read_csv("groceries.csv")

# Predict Week 4 price
data['Predicted_Price_Week4'] = data[['Price_Week2', 'Price_Week3']].mean(axis=1) + (data['Price_Week3'] - data['Price_Week2'])

# Print the predicted prices
print("\nGrocery Data with Predicted Price for Week 4:")
print(data[['Item', 'Predicted_Price_Week4']])

# Define colors for each item
colors = ['#FF5733', '#33C1FF', '#7D33FF', '#33FF57', '#FFC733']  # Orange, Blue, Purple, Green, Yellow

# Plotting the prices
items = data['Item']
weeks = ['Week 1', 'Week 2', 'Week 3', 'Predicted Week 4']
prices = [data['Price_Week1'], data['Price_Week2'], data['Price_Week3'], data['Predicted_Price_Week4']]

plt.figure(figsize=(10, 6))  # Set figure size

for i, item in enumerate(items):
    item_prices = [p[i] for p in prices]
    plt.plot(weeks, item_prices, marker='o', color=colors[i % len(colors)], label=item, linewidth=2)

plt.title('Grocery Price Prediction', fontsize=16)
plt.xlabel('Weeks', fontsize=14)
plt.ylabel('Price', fontsize=14)
plt.grid(True, linestyle='--', alpha=0.7)
plt.legend()
plt.tight_layout()

# Save the graph as an image
plt.savefig('grocery_price_prediction.png')

# Show the graph
plt.show()
