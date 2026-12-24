# 📊 Retail Sales Performance Analysis | Excel Data Analytics Project

![Excel](https://img.shields.io/badge/Microsoft%20Excel-217346?style=for-the-badge&logo=microsoft-excel&logoColor=white)
![Power Query](https://img.shields.io/badge/Power%20Query-Data%20Transformation-blue?style=for-the-badge)
![Power Pivot](https://img.shields.io/badge/Power%20Pivot-Data%20Modeling-green?style=for-the-badge)
![Data Analysis](https://img.shields.io/badge/Data-Analytics-orange?style=for-the-badge)

## 📌 Project Overview

The **Retail Sales Performance Analysis** project focuses on analyzing retail transaction data using Microsoft Excel, Power Query, Power Pivot and PivotTables to generate meaningful business insights.

The objective is to evaluate sales performance, identify customer purchasing patterns, analyze product performance, monitor cancellations and support data-driven business decisions.

This project demonstrates practical data analytics skills, including data organization, data cleaning, KPI development, business reporting and analytical problem-solving.

---

## 🎯 Business Objectives

The primary objectives of this project are:

- Analyze overall retail sales performance.
- Identify top-performing products and customers.
- Evaluate country-wise sales contributions.
- Understand daily and monthly sales trends.
- Analyze order cancellations.
- Calculate key business performance indicators (KPIs).
- Identify data-quality issues and reporting inconsistencies.
- Generate actionable business recommendations.

---

## 🛠️ Tools & Technologies

| Tool | Purpose |
|---|---|
| Microsoft Excel | Data analysis and reporting |
| Power Query | Data cleaning and transformation |
| Power Pivot | Data modeling |
| PivotTables | Sales and customer analysis |
| Excel Formulas | KPI calculations and data validation |
| Excel Charts | Data visualization |
| VBA | Dashboard automation (where implemented) |

---

## 📂 Repository Structure

```text
Retail-Sales-Performance-Analysis/
│
├── Excel/
│   └── Retail Sales.xlsx
│
├── SQL/
│   ├── 01_Create_Database.sql
│   ├── 02_Create_Staging_Table.sql
│   ├── 03_Data_Quality_Checks.sql
│   ├── 04_Data_Cleaning.sql
│   ├── 05_KPI_Analysis.sql
│   ├── 06_Country_Analysis.sql
│   ├── 07_Monthly_Sales.sql
│   └── 08_Product_Customer_Analysis.sql
│
├── PowerBI/
│   └── Retail_Sales_Dashboard.pbix
│
├── Documentation/
│   ├── Project_Report.docx
│   └── Dashboard_Screenshots/
│
└── README.md
```

---

## 📊 Dataset Information

**Dataset:** UCI Online Retail II

**Source:** UCI Machine Learning Repository

**Business Domain:** Retail / E-commerce

**Analysis Period:** December 2009 – December 2011

The dataset contains historical retail transaction information used to analyze sales, customers, products and order activity.

### Key Data Attributes

- Invoice Number
- Stock Code
- Product Description
- Quantity
- Invoice Date
- Unit Price
- Customer ID
- Country

---

## 📁 Workbook Structure

The Excel workbook contains the following worksheets:

| Worksheet | Description |
|---|---|
| Control | Project information and workflow tracking |
| Product_Master | Product-level master data |
| Customer_Master | Customer-level master data |
| Pivot_Analysis | Business analysis using PivotTables |
| Dashboard | Dashboard presentation |

---

## 📈 Key Performance Indicators (KPIs)

The following KPIs were identified from the workbook:

| KPI | Value |
|---|---:|
| Total Sales | 20,972,594.57 |
| Completed Orders | 41,943 |
| Identified Customers | 5,879 (reported KPI) |
| Units Sold | 11,420,305 |
| Average Order Value | 500.03 |
| Cancelled Orders | 8,292 |
| Cancellation Rate | 16.51% |

*Note: These are the figures reported in the submitted workbook. The source transaction-level data was not included as a visible worksheet, so independent row-level reconciliation remains a limitation.*

---

## 🔍 Key Business Insights

### 1. Country-wise Sales Analysis

The United Kingdom contributes approximately 70.2% of total sales.

**Business Recommendation:**
- Strengthen the existing UK market.
- Explore opportunities in other geographical markets.
- Evaluate country-wise profitability and shipping costs.

### 2. Product Performance Analysis

The Regency Cake Stand 3 Tier is the highest-revenue identifiable product in the workbook.

**Business Recommendation:**
- Monitor product demand.
- Maintain appropriate inventory levels.
- Evaluate product profitability before making inventory decisions.

### 3. Customer Analysis

Approximately 3.23 million in sales are associated with missing Customer IDs.

This represents approximately 15.4% of total reported sales.

**Business Recommendation:**
- Investigate missing customer identification.
- Maintain an Unknown Customer category.
- Improve customer data collection and validation.

### 4. Monthly Sales Analysis

November 2011 recorded the highest monthly sales, approximately 1.51 million.

**Business Recommendation:**
- Investigate seasonal purchasing patterns.
- Monitor monthly sales performance.
- Improve inventory planning during high-demand periods.

### 5. Cancellation Analysis

The reported cancellation rate is 16.51%.

**Business Recommendation:**
- Investigate cancellation patterns.
- Identify frequently cancelled products.
- Improve order management processes.

---

## 🧹 Data Quality Improvements

The workbook review identified several areas requiring improvement:

| Data Quality Issue | Finding | Proposed Solution |
|---|---|---|
| Missing Product Descriptions | 483 records | Investigate missing descriptions using product master data |
| Missing Customer IDs | Approximately 3.23 million in associated sales | Classify as Unknown Customer |
| Missing Country | Blank country category | Investigate missing geographical information |
| Monthly Reporting | Daily dates displayed under monthly analysis | Aggregate transactions by calendar month |
| Dashboard | No visible populated dashboard in submitted workbook | Develop KPI cards and interactive visualizations |

These checks are intended to improve reporting accuracy, consistency and reliability.

---

## 📊 Dashboard Development

The proposed management dashboard includes:

**KPI Cards**
- Total Sales
- Total Orders
- Total Customers
- Units Sold
- Average Order Value
- Cancellation Rate

**Visualizations**
- Monthly Sales Trend
- Country-wise Sales Performance
- Top 10 Products by Revenue
- Customer Performance
- Cancellation Analysis

**Interactive Features**
- Country filters
- Date filters
- Product filters
- PivotTable slicers

*Dashboard components should be marked as completed only after they have been implemented and tested in the workbook.*

---

## 💡 Business Recommendations

Based on the analysis, the following recommendations are proposed:

1. Improve customer identification to reduce unassigned customer transactions.
2. Maintain accurate product descriptions and master data.
3. Monitor country-wise sales concentration.
4. Investigate seasonal sales patterns for better inventory planning.
5. Analyze cancellation trends to improve order management.
6. Establish recurring MIS reporting with clearly defined KPIs.
7. Implement data-quality checks before publishing management reports.

---

## 📚 Skills Demonstrated

This project demonstrates practical knowledge of:

- Microsoft Excel
- Data Cleaning and Data Preparation
- Power Query
- Power Pivot
- PivotTables and PivotCharts
- KPI Development
- Sales Performance Analysis
- Customer Analysis
- Product Performance Analysis
- Data Quality Management
- Business Reporting
- Analytical Problem Solving

---

## 🚀 Future Enhancements

The following enhancements can extend this project:

- Develop a fully interactive Excel dashboard.
- Automate recurring MIS reports using VBA.
- Implement a complete Power Query transformation workflow.
- Perform transaction-level data validation.
- Develop customer segmentation analysis.
- Integrate SQL for database querying.
- Build an interactive Power BI dashboard.

---

## 👨‍💻 Author

**Aspiring Data Analyst**

Interested in transforming raw business data into meaningful insights through data analytics, visualization and business intelligence.

**Core Interests:** Data Analysis | Microsoft Excel | Power Query | SQL | Power BI | Business Intelligence

---

## ⭐ Project Objective

The objective of this project is to demonstrate how Excel-based data analytics can transform retail transaction data into actionable business insights and support informed management decisions.

If you find this project useful, feel free to explore the repository and share your feedback!
