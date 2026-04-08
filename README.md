# Day 21 - Sales Dashboard (Data Visualization)

## 📊 Project Overview
This project focuses on visualizing sales data to extract meaningful business insights. Using Python and Matplotlib, a simple dashboard was created to understand sales performance across categories, regions, and time.

## 🎯 Problem Statement
Analyze sales data to:
- Identify top-performing categories
- Understand regional contribution
- Analyze monthly sales trends
- Evaluate profit distribution

## 🛠️ Tools & Technologies
- Python
- Pandas
- Matplotlib

## 🔍 Steps Performed

### 1. Data Loading
- Loaded dataset using Pandas

### 2. Data Cleaning
- Converted "Order Date" to datetime format
- Handled date format issues using `errors='coerce'`

### 3. Data Visualization
- Bar chart for category-wise sales
- Pie chart for region-wise sales
- Line chart for monthly sales trend
- Bar chart for profit by category

## 📈 Key Insights
- Technology category generates the highest revenue
- Sales vary across months indicating trends
- Certain regions contribute more to total sales
- Profit differs significantly across categories

## ▶️ How to Run
```bash
python app.py