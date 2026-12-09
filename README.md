# E-Commerce Revenue, Customer Retention & Business Intelligence

## Project Overview

This project focuses on analysing e-commerce transaction data to understand revenue performance, customer purchasing behaviour, product sales and geographic performance.

The objective is to transform raw retail transaction data into meaningful business insights using Python, PostgreSQL and Power BI.

## Project Objectives

- Analyse overall revenue and sales performance.
- Identify top-performing products and countries.
- Understand customer purchasing behaviour.
- Analyse repeat purchases and customer retention.
- Segment customers using RFM analysis.
- Develop interactive business intelligence dashboards.

## Tools & Technologies

| Tool | Purpose |
|---|---|
| Python | Data cleaning and exploratory data analysis |
| Pandas | Data manipulation |
| PostgreSQL | Data storage and SQL analysis |
| Power BI | Interactive dashboards and visualisation |
| DAX | Measures and business KPIs |
| Jupyter Notebook | Analysis and experimentation |
| Git & GitHub | Version control and project documentation |

## Project Workflow

1. **Data Preparation:** Loaded and examined the retail transaction dataset.
2. **Data Cleaning:** Handled duplicate records, missing values, cancelled transactions and invalid records.
3. **Exploratory Data Analysis:** Analysed sales, revenue, products, customers and countries using Python.
4. **SQL Analysis:** Used PostgreSQL to perform business-focused queries and analysis.
5. **Customer Segmentation:** Applied RFM analysis to understand customer groups.
6. **Power BI Development:** Created four interactive dashboards to present business performance and insights.

## Power BI Dashboards

### 1. Executive Overview
Provides an overview of revenue, orders, customers and monthly revenue trends.

![Executive Overview](screenshots/executive_overview.png)

### 2. Customer Retention & Segmentation
Explores repeat customers, one-time customers and RFM-based customer segments.

![Customer Retention](screenshots/customer_retention.png)

### 3. Product Performance
Highlights top-performing products based on revenue and quantity sold.

![Product Performance](screenshots/product_performance.png)

### 4. Geographic & Sales Analysis
Examines revenue contribution and order distribution across countries, along with sales trends.

![Geographic Sales Analysis](screenshots/geographic_sales_analysis.png)

## Key Analysis Findings

- Analysed over one million original transaction records.
- Identified approximately £20.48 million in cleaned sales revenue.
- Analysed 40,079 unique invoices.
- Identified 5,878 customers with available customer IDs.
- Examined product performance across 4,917 unique products.
- Analysed sales across 43 countries.
- Segmented customers into six RFM-based groups.

## Repository Structure

```text
Ecommerce-Business-Intelligence/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── docs/
├── notebooks/
├── powerbi/
├── reports/
├── screenshots/
├── sql/
├── src/
│
├── .gitignore
├── requirements.txt
└── README.md
```

## Limitations

- Some transactions do not contain customer identification details.
- Customer-level analysis is limited to records with available customer IDs.
- RFM segmentation is based on historical transaction behaviour.
- The analysis is descriptive and does not represent a production forecasting system.

## Learning Outcomes

Through this project, I gained practical experience in data cleaning, exploratory analysis, SQL querying, customer segmentation, DAX measures and interactive dashboard development.

## Author

Anusree Muralikrishnan
Bachelor of Computer Applications (BCA)
VIT Vellore

GitHub: https://github.com/anusree-muralikrishnan