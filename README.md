# MySQL Sales Data Warehouse and ETL

## Overview
This project implements an end-to-end Sales Data Warehouse using MySQL with Python-based ETL scripts.

Raw sales data is loaded into staging tables and transformed into dimension and fact tables following a star schema design.

## Tech Stack
- MySQL 8.0
- Python 3.10
- mysql-connector-python
- Windows Command Prompt

## Data Warehouse Schema
- dim_customer
- dim_date
- dim_product
- fact_sales

## ETL Flow
1. Load customers into dim_customer
2. Load dates into dim_date
3. Load products into dim_product
4. Load sales records into fact_sales

## Project Structure
mysql-sales-etl/
│── data/
│── docs/
│── etl/
│── screenshots/
│── sql/
│── README.md
│── requirements.txt
│── .env



## How to Run

### 1. Create Database Schema
Execute the following file in MySQL Workbench:

sql/schema.sql

### 2. Configure Environment Variables
Create a `.env` file in the project root with the following variables:
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=sales_dw



### 3. Install Dependencies
pip install -r requirements.txt



### 4. Run ETL Scripts
python etl/load_dim_customer.py
python etl/load_dim_date.py
python etl/load_dim_product.py
python etl/load_fact_sales.py




## Proof of Execution
Screenshots demonstrating:
- Project folder structure
- MySQL tables and row counts
- Successful ETL execution

are available in the `screenshots/` folder.
