#Load the CSV using Pandas
import pandas as pd
df=pd.read_csv('/content/sales_data.csv')

#display the first 5 rows, shape, column names, and data types.
print("First  5 rows")
print(df.head())
print("\nShape :\n",df.shape)
print("Columns :\n",df.columns)
print("data types :",df.dtypes)

# NumPy array math
import numpy as np
sales = df['Transaction_Amount'].to_numpy()
print("Mean:", np.nanmean(sales))
print("Sum:", np.nansum(sales))
print("Std:", np.nanstd(sales))


# Pandas filtering & grouping
filtered_df = df[df['Payment_Method'] == 'Credit Card']
print("Filtered rows (Credit Card):")
print(filtered_df.head())
sales_by_category = df.groupby('Product_Category')['Transaction_Amount'].sum()
print("\nTotal sales per category:")
print(sales_by_category)

#Graph representation
import matplotlib.pyplot as plt
sales_by_category.plot(kind='bar', color='orange', edgecolor='black', figsize=(8, 5))
plt.title('Total Sales by Product Category')
plt.xlabel('Product Category')
plt.ylabel('Total Sales Amount')
plt.show()

#Seaborn Library
import seaborn as sns
import matplotlib.pyplot as plt
corr_matrix = df[['Transaction_Amount', 'Discount_Applied', 'Is_Fraudulent']].corr()
plt.figure(figsize=(6, 4))
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt='.2f')
plt.title('Correlation Heatmap of Numeric Columns')
plt.show()
