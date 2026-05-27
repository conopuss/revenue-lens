from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
import shutil
import json
import os

from data_loader import DataLoader
from forecasting import ForeCasting
from segmentation import RFMAnalyzer
from alerts import FullAlertAnalyzer

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*'],
)

def save_uploaded_file(file:UploadFile):
    os.makedirs("uploads",exist_ok=True)
    file_path = f"uploads/{file.filename}"

    with open(file_path,"wb") as buffer:
        shutil.copyfileobj(file.file,buffer)
    return file_path

@app.post("/forecast")
def forecast(
        file: UploadFile = File(...),
        column_mapping: str = Form(...)
):
    mapping = json.loads(column_mapping)
    file_path = save_uploaded_file(file)
    loader = DataLoader(file_path,mapping)
    df = loader.prepare_data()

    forecasting = ForeCasting(df)
    monthly = forecasting.monthly_sales()
    result = forecasting.forecast_sales(monthly)

    return result.to_dict(orient="records")

@app.post("/segmentation")
def segmentation(
        file: UploadFile = File(...),
        column_mapping: str = Form(...)
):
    mapping = json.loads(column_mapping)
    file_path = save_uploaded_file(file)

    loader = DataLoader(file_path,mapping)
    df = loader.prepare_data()
    loader.validate_required_columns(["date", "sales", "customer_id", "order_id"])
    analyzer = RFMAnalyzer(df)
    result = analyzer.calculate_rfm()
    return  result.to_dict(orient='records')

@app.post("/alerts")
def alerts(
        file: UploadFile = File(...),
        column_mapping: str = Form(...)
):
    mapping = json.loads(column_mapping)
    file_path = save_uploaded_file(file)

    loader = DataLoader(file_path,mapping)
    df = loader.prepare_data()
    loader.validate_required_columns(["date", "sales", "category", "subcategory", "profit"])

    alert = FullAlertAnalyzer(df)
    result = alert.generate_all_alerts()
    return  result.to_dict(orient='records')





