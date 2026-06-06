# Geospatial Data Analysis

## Project Overview
This beginner-friendly project analyzes location-based sales data to identify optimal regions for business expansion and recommend new store locations.

## Dataset Description
The dataset `geospatial_sales.csv` contains sample store-level sales data with the following columns:
- StoreID: Unique identifier for each store
- City: City where the store is located
- State: State where the city is located
- Latitude: Latitude coordinate of the store
- Longitude: Longitude coordinate of the store
- Sales: Sales amount for the store (sample values)

There are 36 sample records covering cities such as Chennai, Bangalore, Hyderabad, Mumbai, Delhi, Pune, Kolkata, and Ahmedabad.

## Analysis Performed
- Loaded the dataset using Pandas
- Displayed summary statistics to understand distributions
- Calculated total sales by city
- Identified top-performing and low-performing cities
- Visualized sales by city (bar chart), sales distribution (histogram), and store locations sized by sales (scatter)
- Recommended top 3 expansion locations using a simple heuristic

## Key Findings
- Bangalore has the highest sales.
- Hyderabad shows strong growth potential.
- Pune is recommended for expansion.
- Chennai remains a stable market.

## Business Recommendations
- Prioritize expansion in Pune and other recommended cities to diversify presence.
- Monitor Hyderabad for growth trends and consider additional investment.
- Maintain strong operations in Bangalore and Chennai, which show consistent performance.

## How to Run
1. Ensure Python is installed.
2. Install dependencies:

```bash
python -m pip install pandas matplotlib
```

3. Run the analysis script:

```bash
python geospatial_analysis.py
```

The script will generate three chart images: `city_sales.png`, `sales_distribution.png`, and `top_locations.png`.
