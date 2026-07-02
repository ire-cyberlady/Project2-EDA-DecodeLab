import pandas as pd

df = pd.read_excel("Dataset for Data Analytics.xlsx")

print("Dataset Shape:", df.shape)

print("\nStatistical Summary:")
print(df.describe())

print("\nAverage Total Price:")
print(df["TotalPrice"].mean())

print("\nMedian Total Price:")
print(df["TotalPrice"].median())

print("\nProduct Sold:")
print(df["Product"].value_counts())

print("\nPayment Methods:")
print(df["PaymentMethod"].value_counts())

print("\nOrder Status:")
print(df["OrderStatus"].value_counts())

print("\nReferral Sources:")
print(df["ReferralSource"].value_counts())