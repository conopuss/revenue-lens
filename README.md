# RevenueLens

**E-Commerce Forecasting & Decision Support System**

A full-stack application for forecasting, customer segmentation, and business alerts from uploaded e-commerce datasets.

---

## Overview

RevenueLens accepts a CSV or Excel sales file, maps user-defined column names to internal standards, and produces three analytical outputs:

* **Sales Forecasting** — Linear regression model predicting the next 6 months of revenue
* **Customer Segmentation** — RFM (Recency, Frequency, Monetary) analysis with segment labels such as Champions, Loyal, At Risk, Regular, and Lost
* **Business Alerts** — Declining category detection, churn-risk identification, and low-margin subcategory warnings with recommended actions

---

## Architecture

```text
User (Browser)
     │
     ▼
ASP.NET MVC (Azure App Service)
     │  HTTP POST — multipart/form-data (file + column mapping)
     ▼
Python FastAPI Analytics Service (Render)
     │  JSON response
     ▼
ASP.NET MVC Dashboard (Chart.js)
```

* **Frontend / Backend:** ASP.NET Core MVC (.NET 8)
* **Analytics Service:** Python 3, FastAPI, scikit-learn, pandas
* **Visualization:** Chart.js
* **Deployment:** Azure App Service (.NET) + Render (Python)

---

## Analytics Service Endpoints

Base URL: `https://revenue-lens.onrender.com`

| Method | Endpoint        | Description                                                      |
| ------ | --------------- | ---------------------------------------------------------------- |
| POST   | `/forecast`     | Returns 6-month sales forecast                                   |
| POST   | `/segmentation` | Returns RFM scores and customer segments                         |
| POST   | `/alerts`       | Returns declining categories, churn risks, and low-margin alerts |

Each endpoint accepts `multipart/form-data` with:

* `file` — CSV or Excel file
* `column_mapping` — JSON string mapping internal keys to file column names

---

## Column Mapping

The application supports flexible CSV and Excel structures through dynamic column mapping. Users specify their file's column names via the upload form.

| Key           | Description             | Required                  |
| ------------- | ----------------------- | ------------------------- |
| `date`        | Order/transaction date  | ✅                         |
| `sales`       | Revenue per transaction | ✅                         |
| `customer_id` | Customer identifier     | For segmentation & alerts |
| `order_id`    | Order identifier        | For segmentation          |
| `category`    | Product category        | For alerts                |
| `subcategory` | Product subcategory     | For alerts                |
| `profit`      | Profit per transaction  | For alerts                |

---

## Project Structure

```text
RevenueLens/
├── analytics-python/
│   ├── main.py
│   ├── data_loader.py
│   ├── forecasting.py
│   ├── segmentation.py
│   ├── alerts.py
│   └── requirements.txt
│
└── backend-dotnet/
    ├── RevenueLens.sln
    └── RevenueLens/
        ├── Controllers/
        ├── Services/
        ├── Models/
        ├── ViewModel/
        ├── Views/
        └── wwwroot/
```

---

## Running Locally

### Python Analytics Service

```bash
cd analytics-python
pip install -r requirements.txt
uvicorn main:app --reload
```

Service runs at `http://127.0.0.1:8000`.

---

### ASP.NET Core MVC Application

```bash
cd backend-dotnet
dotnet run
```

---

## Sample Dataset

The application was developed and tested using the Superstore Sales Dataset from Kaggle.

---

## Tech Stack

| Layer             | Technology                  |
| ----------------- | --------------------------- |
| Web Application   | ASP.NET Core MVC (.NET 8)   |
| Analytics Service | Python 3, FastAPI, uvicorn  |
| Data Analysis     | pandas, numpy, scikit-learn |
| Visualization     | Chart.js                    |
| Deployment        | Azure App Service, Render   |
| Version Control   | Git / GitHub                |
