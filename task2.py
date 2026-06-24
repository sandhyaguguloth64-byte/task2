import pandas as pd

# Load data
df = pd.read_csv("data.csv")

# Total customers
total_customers = len(df)

# Churned customers
churned = df[df["Churn"] == "Yes"]
churn_rate = (len(churned) / total_customers) * 100

# Average statistics
avg_login_churned = churned["LoginFrequency"].mean()
avg_login_retained = df[df["Churn"] == "No"]["LoginFrequency"].mean()

avg_support_churned = churned["SupportTickets"].mean()
avg_support_retained = df[df["Churn"] == "No"]["SupportTickets"].mean()

print("Customer Churn Analysis")
print("----------------------")
print(f"Total Customers: {total_customers}")
print(f"Churn Rate: {churn_rate:.2f}%")
print(f"Average Login Frequency (Churned): {avg_login_churned:.2f}")
print(f"Average Login Frequency (Retained): {avg_login_retained:.2f}")
print(f"Average Support Tickets (Churned): {avg_support_churned:.2f}")
print(f"Average Support Tickets (Retained): {avg_support_retained:.2f}")

print("\nInsights:")
print("- Customers with low login frequency are more likely to churn.")
print("- Customers raising more support tickets show higher churn rates.")
print("- Increasing engagement and improving customer support may reduce churn.")
