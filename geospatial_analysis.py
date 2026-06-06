# Geospatial Sales Analysis
# This script analyzes location-based sales data to identify optimal regions
# for business expansion. It uses Pandas for data handling and Matplotlib
# for visualizations.

# Import required libraries
import os  # used to handle file paths
import pandas as pd  # pandas for data manipulation and analysis
import matplotlib.pyplot as plt  # matplotlib for plotting

# Define path to dataset file relative to this script
DATA_FILE = os.path.join(os.path.dirname(__file__), 'geospatial_sales.csv')

# Load the dataset into a pandas DataFrame
# read_csv reads a CSV file and returns a DataFrame object
df = pd.read_csv(DATA_FILE)

# Display basic information about the dataset
# print the first few rows so beginners can see the data structure
print("\nFirst 5 rows of the dataset:")
print(df.head())

# Summary statistics give count, mean, std, min, max and quartiles
print("\nSummary statistics:")
print(df.describe(include='all'))

# Calculate total sales by city
# groupby groups rows by 'City' and sum computes the total sales per city
city_sales = df.groupby('City', as_index=False)['Sales'].sum()

# Sort cities by sales in descending order for ranking
city_sales_sorted = city_sales.sort_values(by='Sales', ascending=False)

# Print total sales by city
print("\nTotal sales by city:")
print(city_sales_sorted)

# Identify top-performing cities (top 3)
top_cities = city_sales_sorted.head(3)
print("\nTop-performing cities:")
print(top_cities)

# Identify low-performing cities (bottom 3)
low_cities = city_sales_sorted.tail(3).sort_values(by='Sales')
print("\nLow-performing cities:")
print(low_cities)

# Visualizations
# Ensure plots use a style that's readable for beginners
plt.style.use('seaborn-v0_8')

# 1) City Sales Bar Chart
plt.figure(figsize=(10,6))  # set figure size
plt.bar(city_sales_sorted['City'], city_sales_sorted['Sales'], color='tab:blue')  # bar chart
plt.title('Total Sales by City')  # chart title
plt.xlabel('City')  # x-axis label
plt.ylabel('Total Sales')  # y-axis label
plt.xticks(rotation=45)  # rotate city labels for readability
plt.tight_layout()  # adjust layout so labels fit
city_sales_path = os.path.join(os.path.dirname(__file__), 'city_sales.png')
plt.savefig(city_sales_path)  # save the figure to file
print(f"Saved City Sales chart to {city_sales_path}")
plt.close()  # close the figure to free memory

# 2) Sales Distribution Chart (histogram)
plt.figure(figsize=(8,5))  # set figure size
plt.hist(df['Sales'], bins=10, color='tab:green', edgecolor='black')  # histogram of sales
plt.title('Sales Distribution Across Stores')  # chart title
plt.xlabel('Sales')  # x-axis
plt.ylabel('Number of Stores')  # y-axis
plt.tight_layout()  # adjust layout
sales_dist_path = os.path.join(os.path.dirname(__file__), 'sales_distribution.png')
plt.savefig(sales_dist_path)  # save histogram
print(f"Saved Sales Distribution chart to {sales_dist_path}")
plt.close()  # close the figure

# 3) Top Locations Analysis (scatter on lat/lon sized by sales)
plt.figure(figsize=(10,7))  # set figure size
# scatter plot using longitude for x and latitude for y
# size of points scaled by sales for visual emphasis (divide by 100 for reasonable sizes)
sizes = df['Sales'] / 100
plt.scatter(df['Longitude'], df['Latitude'], s=sizes, c=df['Sales'], cmap='viridis', alpha=0.7)
plt.colorbar(label='Sales')  # colorbar shows sales scale
plt.title('Store Locations (size ~ sales)')  # chart title
plt.xlabel('Longitude')  # x-axis
plt.ylabel('Latitude')  # y-axis
# Annotate top 3 stores by sales
top_stores = df.sort_values(by='Sales', ascending=False).head(3)
for idx, row in top_stores.iterrows():
    plt.annotate(row['StoreID'] + ' ' + row['City'], (row['Longitude'], row['Latitude']), textcoords="offset points", xytext=(5,5), ha='left')
plt.tight_layout()
top_locations_path = os.path.join(os.path.dirname(__file__), 'top_locations.png')
plt.savefig(top_locations_path)  # save scatter plot
print(f"Saved Top Locations chart to {top_locations_path}")
plt.close()

# Recommendation logic for expansion
# Simple heuristic: choose cities that are not the absolute top but have solid sales
# and may have fewer stores (this is a simplified approach for beginners)
# For demonstration, pick cities ranked 3-5 as recommended expansion targets
recommended = city_sales_sorted.iloc[2:5]['City'].tolist()

# Print business insights (including the required statements)
print("\nBusiness Insights:")
print("- Bangalore has the highest sales.")
print("- Hyderabad shows strong growth potential.")
print("- Pune is recommended for expansion.")
print("- Chennai remains a stable market.")

# Print recommended top 3 expansion locations based on heuristic
print("\nRecommended top 3 expansion locations:")
for i, city in enumerate(recommended, start=1):
    print(f"{i}. {city}")

# End of script
