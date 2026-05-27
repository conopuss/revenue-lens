import os.path
import pandas as pd



class DataLoader:
    default_column_mapping = {
        "date": "Order Date",
        "sales": "Sales",
        "customer_id": "Customer ID",
        "order_id": "Order ID",
        "category": "Category",
        "subcategory": "Sub-Category",
        "profit": "Profit"
    }
    def __init__(self, file_path, column_mapping=None):
        self.file_path = file_path
        self.column_mapping =column_mapping or self.default_column_mapping
        self.df = None

    def load_data(self):
        if not os.path.exists(self.file_path):
            raise Exception(f"File not found at {self.file_path}")

        if self.file_path.endswith(".csv"):
            self.df = pd.read_csv(self.file_path, encoding="latin-1")
        elif self.file_path.endswith((".xlsx",".xls")):
            self.df = pd.read_excel(self.file_path)
        else:
            raise Exception("Unsupported file type. Please upload CSV or Excel file.")
        return self.df

    def rename_columns(self):
        """
        User columns are renamed into internal standard names.
        Example:
        Order Date -> date
        Sales -> sales
        """
        reverse_mapping = {
            user_col: standard_col
            for standard_col,user_col in self.column_mapping.items()
        }
        self.df = self.df.rename(columns=reverse_mapping)
        return  self.df
    def validate_required_columns(self, required_columns=None):
        if required_columns is None:
            required_columns = ["date","sales"]

        missing_columns = [
            col for col in required_columns
            if col not in self.df.columns
        ]
        if missing_columns:
            raise Exception(f"Missing required columns: {missing_columns}")
        return True

    def parse_dates(self):
        self.df['date'] = pd.to_datetime(self.df['date'],errors="coerce")

        if self.df["date"].isna().any():
            raise Exception("Some date values could not be parsed.")

        return self.df

    def create_time_features(self):
        self.df['year'] = self.df['date'].dt.year
        self.df['month'] = self.df['date'].dt.month
        self.df['year_month'] = self.df['date'].dt.to_period('M')
        return self.df
 #   def customer_aggregation(self):

 #       result = self.df.groupby('customer_id').agg(CustomerSpending =('sales','sum'),
 #                                                   TotalOrders=('date','count'),
 #                                                   LastOrder=('date','max'))
 #       return result


#    def category_aggregation(self):
#        result = self.df.groupby(['category','subcategory','year_month']).agg(Sales=('sales','sum'),
#                                                                          Profit=('profit','sum'))
#        return result

    def prepare_data(self):
        self.load_data()
        self.rename_columns()
        self.validate_required_columns()
        self.parse_dates()
        self.create_time_features()

        return self.df







