

# 📊 Python Data Analysis & Visualization Project

A Python-based data analysis project using **NumPy, Pandas, Matplotlib, and Seaborn**. This project focuses on customer sales data and follows a complete workflow of data understanding, inspection, cleaning, exploratory data analysis (EDA), and visualization.

## 📌 Project Overview

This project uses a raw customer sales dataset, prepares a cleaned version, explores the data, and creates meaningful visualizations to understand sales trends and customer-related patterns.

## 🛠️ Libraries Used

- 🔢 **NumPy** — Numerical operations and array-based calculations.
- 🐼 **Pandas** — Loading, inspecting, cleaning, and analyzing tabular data.
- 📈 **Matplotlib** — Creating charts and plots.
- 🎨 **Seaborn** — Creating statistical and data-focused visualizations.

## 📂 Project Structure

```text
Python Project Real/
│
├── DATA/
│   ├── CLEAN_DATA/
│   │   └── cleaned_customer_sales_data.csv
│   │
│   └── RAW/
│       └── messy_customer_sales_data.csv
│
├── DATA_CHART_IMAGE/
│   ├── 01_City_Wise_Total_Amount.png
│   ├── 02_City_Wise_Total_Customer.png
│   ├── 03_Last_Purchase_Date_Wise_Purchase.png
│   ├── 04_Average_Purchase_Amount_by_Gender--City_wise.png
│   ├── 05_06_Monthly_Total&Average_PurchaseAmount.png
│   ├── 07_Age_VS_Purchase_Amount.png
│   ├── 08_Gender-Wise_Feedback_ScoreVSAverage_Purchase_Amount.png
│   ├── 09_City-Wise_Purchase_Amount_Sales.png
│   ├── 10_CustomerAgeVSPurchase_Amount.png
│   ├── 11_Customer_Purchase_Amount_Distribution.png
│   ├── 12_Customer_Data_Correlation_Heatmap.png
│   └── 13_14_Average_PurchaseAmount&Customer_Distribution_by_Gender.png
│
├── DATA_CLEANING/
│   ├── 01_data_understanding.ipynb
│   ├── 02_data_inspection.ipynb
│   ├── 03_data_cleaning.ipynb
│   └── data_loader.py
│
├── DATA_VISUALIZATION/
│   └── 04_Data_Exploratory_analysis.ipynb
│
└── README.md
```

## ⚙️ Project Workflow

1. 🔍 **Data Understanding** — Explore the dataset and understand its columns and contents.
2. 🔎 **Data Inspection** — Inspect the data to identify data-quality issues.
3. 🧹 **Data Cleaning** — Prepare the dataset and save the cleaned data as `cleaned_customer_sales_data.csv`.
4. 📊 **Exploratory Data Analysis (EDA)** — Analyze the cleaned customer sales data.
5. 📈 **Data Visualization** — Create and save charts in the `DATA_CHART_IMAGE` folder.

## 📊 Visualizations

The project includes visualizations covering the following topics:

- 🏙️ City-wise total purchase amount and customer counts.
- 📅 Purchase amount by last purchase date.
- 👥 Average purchase amount by gender and city.
- 📆 Monthly total and average purchase amount.
- 🎂 Age and purchase amount relationships.
- ⭐ Gender-wise feedback score and average purchase amount.
- 💰 City-wise purchase amount.
- 📉 Customer purchase amount distribution.
- 🔥 Customer data correlation heatmap.
- 👤 Gender-wise average purchase amount and customer distribution.

## 💻 Requirements

The following tools and libraries are required:

- Python 3
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Jupyter Notebook

### 📥 Installation

Install the required libraries using pip:

```bash
pip install numpy pandas matplotlib seaborn notebook
```

## 🚀 How to Run

1. Clone or download this repository.
2. Open the project folder in VS Code.
3. Install the required libraries.
4. Open the notebooks in the `DATA_CLEANING` folder and run them in numerical order:
   - `01_data_understanding.ipynb`
   - `02_data_inspection.ipynb`
   - `03_data_cleaning.ipynb`
5. Run `04_Data_Exploratory_analysis.ipynb` from the `DATA_VISUALIZATION` folder.
6. Check the generated chart images in the `DATA_CHART_IMAGE` folder.


## 📁 Dataset

The project contains two dataset files:

- **Raw Dataset:** `DATA/RAW/messy_customer_sales_data.csv`
- **Cleaned Dataset:** `DATA/CLEAN_DATA/cleaned_customer_sales_data.csv`

The raw dataset is used as the input for the data cleaning process, while the cleaned dataset is used for further analysis and visualization.

## 👩‍💻 Author

**Sampriti Samanta**

---

⭐ *This project was created for learning and practicing Python-based data cleaning, exploratory data analysis, and data visualization.*

