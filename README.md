# 📊 Automated Sales MIS & Retail Performance Analytics

### Transforming Retail Transaction Data into Actionable Business Intelligence Using Excel, SQL, Python & Power BI

![Excel](https://img.shields.io/badge/Microsoft%20Excel-217346?style=for-the-badge&logo=microsoftexcel&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-336791?style=for-the-badge&logo=postgresql&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Power BI](https://img.shields.io/badge/Power%20BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white)

---

## 📌 1. Project Overview

The **Automated Sales MIS & Retail Performance Analytics** project is an end-to-end retail analytics initiative designed to transform raw transactional data into meaningful business insights and management reports.

Using the **UCI Online Retail II dataset**, this project analyzes historical retail transactions to evaluate sales performance, product contribution, customer purchasing behaviour, geographical revenue distribution, and order cancellation patterns.

The project integrates four major analytical technologies:

- **Microsoft Excel:** Sales MIS reporting, KPI calculations and management reporting.
- **SQL:** Structured querying, advanced sales analysis and customer segmentation.
- **Python:** Data exploration, data preparation and analytical processing.
- **Power BI:** Business intelligence reporting and interactive visualization.

The primary objective is to demonstrate how business data can be converted into actionable insights that support revenue monitoring, operational efficiency, customer retention and strategic decision-making.

---

## 🎯 2. Business Objectives

The project addresses the following business requirements:

| Business Area | Analytical Objective |
|---|---|
| Sales Performance | Evaluate overall revenue, order volume and sales trends. |
| Product Analysis | Identify top-performing products and revenue contributors. |
| Customer Analytics | Understand customer purchasing behaviour and spending patterns. |
| Geographical Analysis | Evaluate country-wise revenue contribution. |
| Customer Segmentation | Identify valuable customers using RFM analysis. |
| Order Management | Analyze completed orders, returns and cancellations. |
| Management Reporting | Develop structured KPIs for performance monitoring. |
| Data Quality | Identify missing values, inconsistencies and potential reporting errors. |

---

## 📊 3. Executive Business Performance

The Excel MIS analysis provides the following reported business performance indicators.

### Key Performance Indicators

| KPI | Reported Value |
|---|---:|
| Total Sales | 20,972,594.57 |
| Completed Orders | 41,943 |
| Identified Customers | 5,879 |
| Total Units Sold | 11,420,305 |
| Average Order Value | 500.03 |
| Cancelled Orders | 8,292 |
| Cancellation Rate | 16.51% |

**Management Interpretation:**

- The business generated approximately 20.97 million in reported sales.
- The analysis identified 41,943 completed orders.
- The reported customer base consists of 5,879 identified customers.
- Approximately 11.42 million units were sold.
- Average revenue per completed order was approximately 500.03.
- The reported cancellation rate of 16.51% indicates an opportunity to investigate order management and fulfilment processes.

**Important:** These values represent figures reported in the Excel workbook. They should be independently reconciled against the underlying transaction-level dataset before being treated as audited business results. The source workbook does not provide a directly accessible, fully reconciled transaction-level reporting layer.

---

## 📈 4. Key Business Insights & Findings

The analysis identified several important business patterns.

### 4.1 Geographical Sales Performance

**Key Finding:**

The United Kingdom contributes approximately **70.2% of reported total sales**.

**Business Implications:**

- The business has a significant revenue concentration in the UK market.
- International markets represent opportunities for geographical diversification.
- Management should monitor dependency on the primary market.

**Recommendations:**

1. Strengthen customer retention in the UK.
2. Evaluate growth opportunities in other geographical markets.
3. Monitor country-wise revenue contribution.
4. Evaluate profitability alongside geographical sales performance.

### 4.2 Product Performance Analysis

**Key Finding:**

The **Regency Cake Stand 3 Tier** is identified as the highest-revenue identifiable product in the workbook.

**Business Implications:**

- High-performing products require appropriate inventory planning.
- Product-level revenue analysis can support purchasing decisions.
- Identifying high-demand products can improve inventory allocation.

**Recommendations:**

1. Monitor product-level sales performance.
2. Maintain appropriate stock levels.
3. Identify products with declining demand.
4. Evaluate product profitability before making inventory decisions.

### 4.3 Customer Analysis

**Key Finding:**

Approximately **3.23 million** in reported sales are associated with missing Customer IDs.

This represents approximately **15.4% of total reported sales**.

**Business Implications:**

- Missing customer identifiers affect customer-level reporting.
- Customer spending may be understated when unidentified transactions are excluded.
- Customer segmentation becomes less reliable when customer information is incomplete.

**Recommendations:**

1. Improve customer identification processes.
2. Investigate transactions with missing Customer IDs.
3. Maintain an Unknown Customer classification.
4. Introduce customer data validation procedures.

### 4.4 Monthly Sales Performance

**Key Finding:**

November 2011 recorded the highest monthly sales, reaching approximately **1.51 million**.

**Business Implications:**

- Sales activity demonstrates potential seasonal purchasing patterns.
- Peak-demand periods require better inventory planning.
- Historical monthly trends can support sales forecasting.

**Recommendations:**

1. Analyze historical seasonal demand.
2. Prepare inventory ahead of high-demand periods.
3. Monitor monthly revenue growth.
4. Align promotional campaigns with purchasing trends.

### 4.5 Order Cancellation Analysis

**Key Finding:**

The reported order cancellation rate is **16.51%**, representing 8,292 cancelled orders.

**Business Implications:**

- Cancellations may affect revenue realization and operational efficiency.
- Frequently cancelled products require further investigation.
- Order fulfilment processes may benefit from improved monitoring.

**Recommendations:**

1. Analyze cancellation patterns by product.
2. Identify frequently cancelled orders.
3. Investigate potential operational issues.
4. Improve order processing and fulfilment procedures.

---

## 🛠️ 5. Technology Stack

| Technology | Application |
|---|---|
| Microsoft Excel | Sales MIS and management reporting |
| Excel PivotTables | Data aggregation and multidimensional analysis |
| Excel Charts | Business performance visualization |
| SQL | Structured data querying and analysis |
| PostgreSQL-compatible SQL | Advanced analytical queries and reporting |
| Python | Data exploration and analytical processing |
| Pandas | Data manipulation and transformation |
| Jupyter Notebook | Interactive analysis |
| Power BI | Business intelligence reporting |
| Matplotlib / Seaborn | Data visualization, where implemented |

---

## 📂 6. Repository Structure

```text
Automated-Sales-MIS-Excel/
│
├── py files/
│   └── Python analysis scripts
│
├── 01_sales_analysis.sql
│
├── 02_product_analysis.sql
│
├── 03_customer_analysis.sql
│
├── 04_advanced_analysis.sql
│
├── 05_rfm_segmentation.sql
│
├── Retail Sales.xlsx
│
├── uci_retail_sales.pbix
│
├── uci_sales.ipynb
│
├── LICENSE
│
└── README.md
```

### File Descriptions

| File | Description |
|---|---|
| `Retail Sales.xlsx` | Excel-based retail sales analysis and MIS reporting workbook. |
| `uci_retail_sales.pbix` | Power BI retail sales reporting file. |
| `uci_sales.ipynb` | Jupyter Notebook containing Python-based analysis. |
| `01_sales_analysis.sql` | Sales performance and monthly revenue analysis. |
| `02_product_analysis.sql` | Product performance and geographical revenue analysis. |
| `03_customer_analysis.sql` | Customer purchasing behaviour and spending analysis. |
| `04_advanced_analysis.sql` | Advanced analytical queries and business performance analysis. |
| `05_rfm_segmentation.sql` | Customer segmentation using Recency, Frequency and Monetary metrics. |
| `py files/` | Supporting Python analysis scripts. |

---

## 📁 7. Dataset Information

**Dataset:** UCI Online Retail II

**Source:** UCI Machine Learning Repository

**Business Domain:** Retail / E-commerce

**Analysis Period:** December 2009 – December 2011

The dataset contains historical transactional information from a UK-based online retail business.

### Dataset Attributes

| Column | Description |
|---|---|
| InvoiceNo | Unique invoice or transaction identifier |
| StockCode | Unique product identifier |
| Description | Product description |
| Quantity | Number of units purchased |
| InvoiceDate | Transaction date and time |
| UnitPrice | Price per unit |
| CustomerID | Unique customer identifier |
| Country | Customer's geographical location |

### Data Quality Challenges

The dataset contains several real-world data-quality issues:

- Missing customer identifiers.
- Missing product descriptions.
- Negative quantities representing returns or cancellations.
- Potential duplicate transactions.
- Missing geographical information.
- Inconsistent transaction records.

These challenges provide an opportunity to demonstrate practical data cleaning, validation and transformation techniques.

---

## 🔍 8. Analytical Framework

The project follows five major analytical dimensions.

### 8.1 Sales Performance Analysis

**Objective:** Evaluate overall business performance and identify revenue trends.

Key analytical areas:

- Total gross sales.
- Total net sales.
- Monthly revenue trends.
- Completed order volume.
- Average order value.
- Month-over-month revenue growth.
- Returns and cancellation analysis.

**Business Value:** Helps management monitor revenue performance, identify growth opportunities and understand historical sales patterns.

### 8.2 Product Performance Analysis

**Objective:** Identify products contributing the highest revenue and sales volume.

Key analytical areas:

- Top 10 products by revenue.
- Product-wise sales contribution.
- Quantity sold by product.
- Product demand patterns.
- Product revenue ranking.
- Product return rates.

**Business Value:** Supports inventory optimization, product portfolio management and purchasing decisions.

### 8.3 Customer Analytics

**Objective:** Understand customer purchasing behaviour and identify high-value customers.

Key analytical areas:

- Customer-wise revenue contribution.
- Total spending per customer.
- Number of orders per customer.
- Customer purchase frequency.
- Average customer value.
- Repeat customer identification.

**Business Value:** Helps develop customer retention strategies and identify valuable customer groups.

### 8.4 Geographical Sales Analysis

**Objective:** Evaluate business performance across geographical markets.

Key analytical areas:

- Country-wise revenue.
- Country-wise order volume.
- Customer distribution.
- Revenue contribution percentage.
- Geographical revenue concentration.

**Business Value:** Helps management evaluate market performance and identify geographical expansion opportunities.

### 8.5 RFM Customer Segmentation

**Objective:** Classify customers based on their purchasing behaviour and monetary contribution.

RFM stands for:

| Metric | Definition | Business Interpretation |
|---|---|---|
| Recency | Time since the customer's last purchase | How recently did the customer purchase? |
| Frequency | Number of purchases made | How frequently does the customer purchase? |
| Monetary | Total amount spent by the customer | How much revenue does the customer generate? |

Potential customer segments include:

- Champions
- Loyal Customers
- Potential Loyalists
- Recent Customers
- At-Risk Customers
- Hibernating Customers

**Business Value:** Supports targeted marketing, personalized promotions and customer retention initiatives.

---

## 💻 9. SQL Analysis

The project includes five SQL scripts designed to address different business analytical requirements.

| SQL Script | Analytical Focus |
|---|---|
| `01_sales_analysis.sql` | Sales performance, revenue calculations and monthly reporting |
| `02_product_analysis.sql` | Top-performing products and country-wise revenue |
| `03_customer_analysis.sql` | Customer purchasing behaviour and spending |
| `04_advanced_analysis.sql` | Advanced business analysis and analytical queries |
| `05_rfm_segmentation.sql` | Customer segmentation using RFM methodology |

### SQL Concepts Demonstrated

- SELECT statements and filtering.
- Aggregate functions.
- GROUP BY and ORDER BY.
- Common Table Expressions (CTEs).
- SQL Views.
- Date-based aggregations.
- CASE statements.
- Window functions.
- RANK and LAG functions.
- Customer segmentation.
- Revenue and return calculations.

**SQL Environment:** PostgreSQL-compatible SQL syntax.

The scripts reference analytical objects such as `retail_transactions`, `vw_sales` and `customer_rfm`. These objects must be created or populated before executing the corresponding queries.

---

## 🐍 10. Python Analysis

Python provides an additional analytical layer for exploring and processing retail transaction data.

The project includes a Jupyter Notebook and supporting Python scripts.

### Analytical Activities

1. Data loading and exploration.
2. Data-quality assessment.
3. Data cleaning and preparation.
4. Sales trend analysis.
5. Product-level analysis.
6. Customer-level analysis.
7. Data visualization.

### Python Libraries

- Pandas
- NumPy
- Matplotlib
- Seaborn
- Jupyter Notebook

---

## 📊 11. Excel-Based Sales MIS

Microsoft Excel serves as the management reporting component of this project.

The workbook is designed to support structured sales analysis, KPI monitoring and business reporting.

### Core Reporting Areas

| Reporting Area | Business Purpose |
|---|---|
| Sales Performance | Monitor overall sales performance |
| Product Analysis | Identify revenue-generating products |
| Customer Analysis | Evaluate customer contribution |
| Geographical Analysis | Compare country-wise sales |
| Order Analysis | Monitor completed and cancelled orders |
| KPI Reporting | Provide management with performance indicators |

### Management KPIs

The key indicators include:

1. Total Sales.
2. Total Orders.
3. Total Customers.
4. Units Sold.
5. Average Order Value.
6. Cancellation Rate.

---

## 🧹 12. Data Quality & Transformation

Reliable management reporting requires consistent data preparation and validation.

The analysis identifies the following improvement areas:

| Data Quality Issue | Finding | Recommended Action |
|---|---|---|
| Missing Product Descriptions | 483 records | Investigate missing descriptions using product master data |
| Missing Customer IDs | Approximately 3.23 million in associated sales | Classify unidentified customers separately |
| Missing Country Information | Blank geographical category | Investigate missing location information |
| Negative Quantities | Returns and cancellations | Separate positive sales from negative transactions |
| Monthly Reporting | Inconsistent date aggregation | Standardize calendar-month aggregation |
| Duplicate Transactions | Potential duplicate records | Investigate transaction uniqueness |

A reliable sales MIS should distinguish between:

- Gross Sales
- Returns
- Cancellations
- Net Sales

This distinction helps prevent revenue overstatement and improves reporting accuracy.

---

## 💡 13. Business Recommendations

Based on the reported findings, the following business actions are recommended:

| Priority | Recommendation | Expected Business Benefit |
|---|---|---|
| High | Improve customer identification | More reliable customer analytics |
| High | Investigate the 16.51% cancellation rate | Better order management |
| High | Monitor UK revenue concentration of 70.2% | Improved geographical risk management |
| High | Improve transaction-level data validation | More accurate MIS reporting |
| Medium | Analyze monthly sales seasonality | Better inventory planning |
| Medium | Monitor top-performing products | Improved product management |
| Medium | Implement RFM segmentation | Better customer retention |
| Medium | Standardize KPI definitions | Consistent management reporting |

---

## 🚀 14. How to Use This Project

### Step 1: Clone the Repository

```bash
git clone https://github.com/rudrascience/Automated-Sales-MIS-Excel.git
```

### Step 2: Navigate to the Project Directory

```bash
cd Automated-Sales-MIS-Excel
```

### Step 3: Explore the Excel MIS

Open:

```text
Retail Sales.xlsx
```

Review the available worksheets, analytical summaries and reported business KPIs.

### Step 4: Explore the Python Analysis

Install the required libraries:

```bash
pip install pandas numpy matplotlib seaborn jupyter openpyxl
```

Launch Jupyter Notebook:

```bash
jupyter notebook
```

Open:

```text
uci_sales.ipynb
```

### Step 5: Execute SQL Analysis

Use a PostgreSQL-compatible SQL environment.

Prepare the required source tables and analytical views before executing the SQL scripts.

Recommended execution order:

1. `01_sales_analysis.sql`
2. `02_product_analysis.sql`
3. `03_customer_analysis.sql`
4. `04_advanced_analysis.sql`
5. `05_rfm_segmentation.sql`

Note: The required source tables and RFM analytical objects must be available in the database.

### Step 6: Explore Power BI Reporting

Open:

```text
uci_retail_sales.pbix
```

Use Power BI Desktop to explore the available reporting components.

---

## 📈 15. Future Enhancements

The following enhancements can further strengthen the project:

1. Develop a fully automated Excel MIS reporting workflow.
2. Integrate Power Query for repeatable data transformation.
3. Implement VBA-based report automation where appropriate.
4. Establish automated data-quality validation checks.
5. Build a standardized SQL data preparation pipeline.
6. Develop advanced RFM customer segmentation.
7. Introduce customer lifetime value analysis.
8. Implement sales forecasting and trend prediction.
9. Develop interactive Power BI dashboards.
10. Establish consistent KPI definitions across Excel, SQL and Python.

---

## 🧠 16. Skills Demonstrated

This project demonstrates practical experience in:

**Data Analytics**
- Exploratory Data Analysis (EDA)
- Data Cleaning and Transformation
- Business Data Analysis
- KPI Development
- Data Quality Management

**Microsoft Excel**
- Sales MIS Reporting
- PivotTables
- Business Reporting
- KPI Calculations
- Data Visualization

**SQL**
- Data Aggregation
- Analytical Queries
- Window Functions
- CTEs
- Customer Segmentation
- Revenue Analysis

**Python**
- Pandas
- NumPy
- Data Processing
- Exploratory Analysis
- Data Visualization

**Business Intelligence**
- Sales Performance Monitoring
- Customer Analytics
- Product Performance Analysis
- Geographical Analysis
- Management Reporting

---

## 👨‍💻 17. Author

**Rudra Science**

Aspiring Data Analyst passionate about transforming raw business data into meaningful insights through data analytics, business intelligence and visualization.

**Core Skills:** Microsoft Excel | SQL | Python | Power BI | Data Analytics | Business Intelligence

---

## ⭐ 18. Project Objective

The ultimate objective of this project is to demonstrate how retail transaction data can be transformed into structured management information through analytical techniques, business reporting and data visualization.

By combining Excel, SQL, Python and Power BI, this project showcases an end-to-end analytical approach to understanding sales performance, identifying business opportunities and supporting data-driven management decisions.

If you find this project useful, feel free to explore the repository and share your feedback!

---
