import pandas as pd
import matplotlib.pyplot as plt
excel_file = pd.ExcelFile("My Project/My Meesho Project/meesho_shadow_loss.xlsx")
print(excel_file.sheet_names)
Orders_df=pd.read_excel("My Project/My Meesho Project/meesho_shadow_loss.xlsx", sheet_name="Orders")
print(Orders_df.head(5))
Order_items_df=pd.read_excel("My Project/My Meesho Project/meesho_shadow_loss.xlsx", sheet_name="Order_items")
print(Order_items_df.head(5))
## checking null value
Orders_df['order_delivered_customer_date'] = (
    Orders_df['order_delivered_customer_date']
    .fillna('Not Delivered')
)
print(Orders_df.isnull().sum())
print(Order_items_df.isnull().sum())
## Check status or change into only delivered/inprogress/cancelled/returened
# Lowercase convert
Orders_df['order_status'] = (
    Orders_df['order_status']
    .str.lower()
)
Order_items_df['Return_status'] = (
    Order_items_df['Return_status']
    .str.lower()
)
# Delivered count
delivered_count = (
    Orders_df['order_status']
    == 'delivered'
).sum()

# Cancelled count
canceled_count = (
    Orders_df['order_status']
    == 'canceled'
).sum()

# Returned count
returned_count = (
    Order_items_df['Return_status']
    == 'returned'
).sum()

# Final Output
print("Delivered Orders :", delivered_count)

print("Canceled Orders :", canceled_count)

print("Returned Orders :", returned_count)
## Success Rate KPI
success_rate=(
    Orders_df['order_status'] == 'delivered').sum()/ len(Orders_df) *100
print("success_rate:", success_rate)

#Shadow Loss rate analysis
shadow_loss_rate=(
    Orders_df['order_status'].isin(['canceled','unavailable']).sum()/len(Orders_df)    
)*100
print("shadow_loss_rate:",shadow_loss_rate )
# Danger/Risk analysis
high_risk_orders = Orders_df[
    Orders_df['order_status']
    .isin(['canceled', 'unavailable'])
]

#print(high_risk_orders.head())
## visulaization 
import matplotlib.pyplot as plt

Orders_df['order_status'].value_counts().plot(
    kind='pie',
    autopct='%1.1f%%'
)

plt.title("Order Status Distribution")

plt.show()
## Bar chart
Orders_df['order_status'].value_counts().plot(
    kind='bar'
)

plt.title("Order Status Count")

plt.show()








