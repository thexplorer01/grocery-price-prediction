# Grocery prices over four weeks

This small pandas exercise reads [five grocery items](groceries.csv), calculates a fourth price from the last two observations and plots the result with Matplotlib.

## Check the calculation

Rice costs 62 in week 2 and 65 in week 3. The script takes their average (63.5) and adds the change (3), giving **66.5**. Week 1 appears in the chart. Quantity is recorded but does not affect the estimate.

![Three recorded prices and one estimate per item](grocery_price_prediction.png)

## Run

Use a Python environment with a graphical display. From this directory:

```bash
python -m pip install pandas matplotlib
python read_csv.py
```

The script prints estimates, writes `grocery_price_prediction.png` and opens the plot. Use a working copy if you want to keep the original image unchanged.

[read_csv1.py](read_csv1.py) is an earlier version with repeated calculations. The hidden `.PY` file contains separate Python basics exercises.

## Limits

This is an arithmetic rule with no observed fourth week to check it against. Try adding actual week 4 prices and comparing errors with simply carrying week 3 forward.
