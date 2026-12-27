# 📊 Automated Sales MIS & Retail Performance Analysis

**Transforming raw retail transaction data into actionable business insights using Microsoft Excel, SQL and Python.**

[![Excel](https://img.shields.io/badge/Microsoft-Excel-217346?style=flat&logo=microsoft-excel&logoColor=white)](https://www.microsoft.com/en-in/microsoft-365/excel)
[![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=flat&logo=python&logoColor=white)](https://www.python.org/)
[![SQL](https://img.shields.io/badge/SQL-PostgreSQL-4169E1?style=flat&logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?style=flat&logo=jupyter&logoColor=white)](https://jupyter.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

---

## 📌 Project Overview

The **Automated Sales MIS & Retail Performance Analysis** project focuses on transforming retail transaction data into meaningful business intelligence through data cleaning, exploratory analysis, SQL querying, customer segmentation and Excel-based management reporting.

The project uses the UCI Online Retail II dataset to examine retail business performance across multiple dimensions, including sales revenue, products, customers, geographical markets and purchasing behaviour.

The objective is to demonstrate how data analytics tools can help businesses move beyond raw transaction reporting and develop a structured, data-driven approach to sales performance monitoring and management decision-making.

The project combines:

- **Microsoft Excel:** Sales MIS reporting, KPI analysis and business reporting.
- **SQL:** Structured querying, sales analysis and customer segmentation.
- **Python:** Data exploration, analytical processing and visualization.
- **Jupyter Notebook:** Interactive analysis and documentation of the analytical workflow.

---

## 🎯 Business Objectives

The analysis addresses several important business questions:

1. **Sales Performance:** How is the business performing in terms of revenue, order volume and sales trends?
2. **Product Performance:** Which products generate the highest revenue and contribute most to overall sales?
3. **Customer Analysis:** Who are the most valuable customers, and how frequently do they purchase?
4. **Geographical Performance:** Which countries contribute the largest share of total revenue?
5. **Customer Segmentation:** How can customers be classified based on their purchasing behaviour and monetary contribution?
6. **Order Analysis:** What patterns can be identified in completed and cancelled transactions?
7. **Business Intelligence:** How can historical transaction data be converted into meaningful KPIs and management reports?

The ultimate goal is to support better business decisions through structured reporting and analytical insights.

---

## 🛠️ Technology Stack

| Technology | Application |
|---|---|
| Microsoft Excel | MIS reporting, KPI calculations and business reporting |
| Excel PivotTables | Aggregation and multidimensional analysis |
| Excel Charts | Sales performance visualization |
| SQL | Data querying and analytical reporting |
| PostgreSQL-compatible SQL | Advanced analytical queries and views |
| Python | Data processing and exploratory analysis |
| Pandas | Data manipulation and transformation |
| Jupyter Notebook | Interactive data analysis |
| Matplotlib / Seaborn | Data visualization, where implemented |

---

## 📂 Repository Structure

The repository is organized into Excel, SQL and Python-based analytical components.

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
| `uci_sales.ipynb` | Jupyter Notebook containing Python-based retail sales analysis. |
| `01_sales_analysis.sql` | Sales performance analysis, revenue calculations and monthly sales reporting. |
| `02_product_analysis.sql` | Product performance analysis and country-wise revenue analysis. |
| `03_customer_analysis.sql` | Customer purchasing behaviour and customer-level spending analysis. |
| `04_advanced_analysis.sql` | Advanced SQL-based business analysis. |
| `05_rfm_segmentation.sql` | Customer segmentation using Recency, Frequency and Monetary metrics. |
| `py files/` | Additional Python scripts supporting the analytical workflow. |

---

## 📊 Dataset Information

**Dataset:** Online Retail II

**Source:** UCI Machine Learning Repository

**Business Domain:** Retail / E-commerce

**Analysis Period:** December 2009 – December 2011

The dataset contains historical transactional records from a UK-based online retail business.

It provides transaction-level information that can be used to evaluate sales performance, product demand, customer purchasing behaviour and geographical revenue distribution.

### Key Dataset Attributes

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

### Important Data Considerations

The dataset contains real-world data-quality challenges, including:

- Missing customer identifiers.
- Missing product descriptions.
- Negative quantities representing returns or cancellations.
- Inconsistent transaction records.
- Potential duplicate transactions.
- Missing or inconsistent geographical information.

These issues make the dataset suitable for demonstrating practical data-cleaning and analytical techniques.

---

## 📈 Analytical Framework

The project approaches retail analytics through five major analytical areas.

### 1. Sales Performance Analysis

**Objective:** Understand overall business performance and identify revenue trends.

Key analytical areas:

- Total gross sales.
- Total net sales.
- Monthly revenue trends.
- Order volume.
- Average order value.
- Sales growth patterns.
- Returns and cancellation analysis.

**Business Value:**

Helps management understand overall revenue performance, monitor business growth and identify periods of high or declining sales activity.

### 2. Product Performance Analysis

**Objective:** Identify products driving the highest revenue and sales volume.

Key analytical areas:

- Top 10 products by revenue.
- Product-wise sales contribution.
- Quantity sold by product.
- Product demand patterns.
- Revenue concentration across products.

**Business Value:**

Supports inventory planning, product portfolio management and identification of high-performing products.

### 3. Customer Analysis

**Objective:** Understand customer purchasing behaviour and identify valuable customers.

Key analytical areas:

- Customer-wise revenue contribution.
- Number of orders per customer.
- Total customer spending.
- Average purchase value.
- Last purchase date.
- Customer purchase frequency.

**Business Value:**

Helps identify high-value customers, understand purchasing patterns and develop customer retention strategies.

### 4. Geographical Sales Analysis

**Objective:** Evaluate sales performance across different geographical markets.

Key analytical areas:

- Country-wise revenue.
- Country-wise order volume.
- Customer distribution.
- Geographical sales contribution.
- Revenue concentration.

**Business Value:**

Helps management identify key markets, evaluate geographical dependencies and explore opportunities for expansion.

### 5. RFM Customer Segmentation

**Objective:** Segment customers based on their purchasing behaviour.

RFM stands for:

| Metric | Definition | Business Interpretation |
|---|---|---|
| Recency | Time since the customer's last purchase | How recently did the customer purchase? |
| Frequency | Number of purchases made | How frequently does the customer purchase? |
| Monetary | Total amount spent by the customer | How much revenue does the customer generate? |

RFM analysis provides a structured approach to understanding customer value and purchasing engagement.

Potential customer segments include:

- Champions
- Loyal Customers
- Potential Loyalists
- Recent Customers
- At-Risk Customers
- Hibernating Customers

**Business Value:**

Supports targeted marketing, customer retention, personalized promotions and customer lifetime value improvement initiatives.

---

## 🧮 Key Business Performance Indicators

The project focuses on developing and monitoring important retail business KPIs.

| KPI | Business Purpose |
|---|---|
| Total Sales | Measures overall revenue generated |
| Gross Revenue | Measures sales before returns |
| Net Revenue | Measures revenue after applicable returns |
| Total Orders | Measures transaction volume |
| Total Customers | Measures identified customer base |
| Units Sold | Measures product sales volume |
| Average Order Value | Measures average revenue per order |
| Cancellation Rate | Measures the proportion of cancelled orders |
| Customer Purchase Frequency | Measures repeat purchasing behaviour |
| Revenue Contribution % | Measures the contribution of individual products or markets |

These KPIs provide management with a consolidated view of business performance.

**Note:** KPI definitions and calculation logic should remain consistent across Excel, SQL and Python to ensure reporting accuracy.

---

## 🔍 Key Business Insights

The existing workbook analysis highlights several opportunities for business improvement.

### 1. Geographical Revenue Concentration

The United Kingdom contributes approximately 70.2% of reported total sales.

**Business Recommendation:**

- Strengthen the existing UK customer base.
- Evaluate opportunities in other geographical markets.
- Monitor revenue concentration risks.
- Assess profitability alongside revenue contribution.

### 2. Product Performance

The Regency Cake Stand 3 Tier is identified as the highest-revenue identifiable product in the workbook.

**Business Recommendation:**

- Monitor product demand.
- Maintain appropriate inventory levels.
- Evaluate product profitability.
- Identify opportunities to expand high-performing product categories.

### 3. Customer Identification

Approximately 3.23 million in reported sales are associated with missing Customer IDs.

This represents approximately 15.4% of reported total sales.

**Business Recommendation:**

- Improve customer identification processes.
- Investigate transactions with missing Customer IDs.
- Maintain an Unknown Customer classification.
- Improve customer data collection and validation.

### 4. Monthly Sales Performance

November 2011 recorded the highest monthly sales, at approximately 1.51 million.

**Business Recommendation:**

- Investigate seasonal purchasing behaviour.
- Prepare inventory for high-demand periods.
- Monitor monthly revenue performance.
- Develop seasonality-based sales strategies.

### 5. Order Cancellation Analysis

The workbook reports a cancellation rate of approximately 16.51%.

**Business Recommendation:**

- Investigate cancellation patterns.
- Identify frequently cancelled products.
- Examine potential operational issues.
- Improve order processing and fulfilment procedures.

**Important:** These figures are reported workbook-level findings. They should be independently reconciled against the underlying transaction data before being treated as validated business results.

---

## 🧹 Data Quality & Transformation

Data quality is an essential component of reliable management reporting.

The project identifies several areas requiring attention.

| Data Quality Issue | Business Impact | Recommended Action |
|---|---|---|
| Missing Customer IDs | Incomplete customer-level reporting | Classify unidentified customers separately |
| Missing Product Descriptions | Inaccurate product reporting | Investigate using product master data |
| Negative Quantities | Incorrect sales aggregation if untreated | Separate returns and cancellations |
| Missing Country Information | Incomplete geographical reporting | Investigate missing location records |
| Inconsistent Date Aggregation | Incorrect monthly reporting | Standardize calendar-month aggregation |
| Duplicate Transactions | Potential revenue overstatement | Investigate transaction uniqueness |

A reliable sales MIS should distinguish between gross sales, returns, cancellations and net sales.

This prevents misleading business conclusions and improves the reliability of management reports.

---

## 💻 SQL Analysis

The repository includes five SQL scripts organized around different business analytical requirements.

| SQL Script | Analytical Focus |
|---|---|
| `01_sales_analysis.sql` | Sales performance, sales views and monthly revenue |
| `02_product_analysis.sql` | Top-performing products and country-wise revenue |
| `03_customer_analysis.sql` | Customer purchase behaviour and spending |
| `04_advanced_analysis.sql` | Advanced business and analytical queries |
| `05_rfm_segmentation.sql` | Customer segmentation using RFM methodology |

### SQL Techniques Demonstrated

- SELECT statements and filtering.
- Aggregate functions.
- GROUP BY and ORDER BY.
- Common Table Expressions (CTEs), where implemented.
- SQL Views.
- Date-based aggregations.
- Conditional filtering.
- Window functions, where implemented.
- Customer segmentation.

The SQL scripts use PostgreSQL-compatible syntax, including functions such as `DATE_TRUNC()` and aggregate `FILTER` clauses.

---

## 🐍 Python Analysis

The repository also includes Python-based analysis through a Jupyter Notebook and supporting Python scripts.

The Python component provides an environment for exploring transaction data, performing analytical transformations and extracting meaningful patterns.

Key analytical areas include:

- Data loading and exploration.
- Data-quality assessment.
- Data cleaning and preparation.
- Sales trend analysis.
- Product-level analysis.
- Customer-level analysis.
- Data visualization.

Python provides an additional analytical layer that complements the Excel and SQL workflows.

---

## 📊 Excel-Based MIS Reporting

The Excel workbook serves as the management reporting component of the project.

It focuses on presenting retail performance through structured worksheets, analytical summaries
