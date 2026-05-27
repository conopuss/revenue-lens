import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression



class ForeCasting:
    def __init__(self,df):
        self.df = df

    def monthly_sales(self):
        x = self.df.groupby('year_month')['sales'].sum()
        monthly_sales = pd.DataFrame({'monthly_sales':x}).reset_index()
        return  monthly_sales


    def forecast_sales(self,monthly_sales, months=6):
        monthly_sales = monthly_sales.copy()
        monthly_sales['time'] = np.arange(len(monthly_sales))

        x = monthly_sales[['time']]
        y = monthly_sales['monthly_sales']

        model = LinearRegression()
        model.fit(x,y)
        future_time = pd.DataFrame({
            'time':np.arange(len(monthly_sales), len(monthly_sales) + months)
        })

        future_sales = model.predict(future_time)

        last_period = monthly_sales['year_month'].iloc[-1]

        forecasted_months = [
            (last_period +i ).strftime('%Y-%m') for i in range(1,months +1)

        ]
        future_data = pd.DataFrame({
            'year_month':forecasted_months,'forecasted_sales':future_sales})

        return future_data






