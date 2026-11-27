# Retail Profit Prediction and Customer Segmentation

Can a retailer flag sales that might lose money before approving them? This project explores that question with two models. One classifies a sales line as likely profitable or loss-making. The other estimates the profit amount. It also groups customers by purchase behavior so the business can test different retention and discount strategies.

I built this as my AI & Machine Learning internship project at **Primeor Solutions**. It was my first end-to-end machine learning project, from cleaning a raw CSV to testing models on a later year of data and proposing how the results could support a business decision.

## What I built

| Notebook | Work |
| --- | --- |
| [01 Data Preparation](01_Data_Preparation.ipynb) | Cleaned duplicates, missing values, mixed date formats, categorical whitespace, and numeric formatting. Checked invalid values and reviewed unusually high sales. |
| [02 Exploratory Data Analysis](02_Exploratory_Data_Analysis.ipynb) | Compared sales and profit across products, categories, regions, customer segments, discount bands, and months. |
| [03 Feature Engineering](03_Feature_Engineering.ipynb) | Derived calendar and per-item sales features, checked correlations, and prepared classification and regression targets. |
| [04 Machine Learning](04_Machine_Learning.ipynb) | Trained logistic regression, linear regression, and random forest models. Used chronological splits, training-only preprocessing, and permutation importance. Scored fictional sales and flagged rows for review. |
| [05 Customer Segmentation](05_Customer_Segmentation.ipynb) | Used the elbow method and K-Means to group customers by spending, order count, and average discount. Visualized and profiled the groups. |

## Results from the internship project

The historical project used **51,270 cleaned sales line items** from 2011–2014. I compared candidate models using 2013 validation data and evaluated the selected models on 2014 after training on 2011–2013. The figures below are from the original project. Running this public demo produces its own results on fictional data.

| Result | Historical finding |
| --- | --- |
| Profit or loss classification | Logistic regression achieved **93.21% accuracy** and caught **3,525 of 4,309 actual losses** (about **82%**). |
| Profit amount estimation | Random forest regression reached an **MAE of 34.78**, versus **59.03** for the linear baseline, a **41% reduction** in average absolute error. Its test R² was **0.720**. |
| Customer segmentation | K-Means grouped **795 customer profiles** into three segments. The highest-spending group also placed the most orders per customer on average. |

![Average recorded profit declines across discount bands, from 61.05 on sales with no discount to a loss of 111.64 on sales with discounts above 60%.](assets/discount-vs-profit.png)

The chart shows a historical association. Sales with no discount averaged **61.05** in profit per line, and sales with discounts above **60%** averaged a **loss of 111.64**. Differences in product and customer mix can contribute to that gap. My recommendation was to review price, costs, and discount when either model signals a potential loss.

## Run the public demo

The repo uses [fictional retail data](data/Synthetic_Retail_Sales.csv) generated independently by [generate_sample_data.py](generate_sample_data.py). The file includes deliberate cleaning issues such as missing names, missing profit values, duplicate rows, and mixed date formats. The original customer-level data and internship submission are private.

1. Download or clone the repository and open a terminal in its root folder.
2. With Python 3.11 or later, install the packages and start JupyterLab.

   ```bash
   python -m pip install -r requirements.txt
   python -m jupyterlab
   ```

3. Open the notebooks in the table above and run each from top to bottom in order. Notebook 01 creates the `outputs/` folder. The later notebooks read and write their generated CSVs there.

## Limitations

The classifier excludes break-even rows, and its predictions apply to sales line items. A review flag is a starting point for checking a sale. The original test period was 2014, so the models would need testing on recent sales before live use. Customer names served as the grouping identifier in the original project, which can merge different customers who share a name.

## Tools

Python, pandas, Matplotlib, scikit-learn, and JupyterLab.
