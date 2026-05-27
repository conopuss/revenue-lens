


from segmentation import RFMAnalyzer
import pandas as pd

class FullAlertAnalyzer:
    def __init__(self,df):
        self.df = df


    def declining_category_3m(self):
        last_date = self.df['date'].max()
        last_3_start = last_date - pd.DateOffset(months=3)
        previous_3_start = last_date - pd.DateOffset(months=6)


        previous_df = self.df[
            (self.df['date'] >= previous_3_start) &
            (self.df['date'] < last_3_start)
        ]

        last_df = self.df[(self.df['date'] >= last_3_start) &
                          (self.df['date'] <=last_date)]
        previous_sales = previous_df.groupby(['category','subcategory'])['sales'].sum()
        last_sales = last_df.groupby(['category','subcategory'])['sales'].sum()


        result = pd.DataFrame({'previous3m_sales':previous_sales,
                               'last_3m_sales':last_sales}).fillna(0)
        result['alert'] = result.apply(lambda x: 'Declining' if x['last_3m_sales'] <
                                       x['previous3m_sales'] else 'Ok', axis=1)

        result['previous3m_sales'] = result['previous3m_sales'].round(2)
        result['last_3m_sales'] = result['last_3m_sales'].round(2)
        return result.reset_index()

    def calculate_recency_score(self):
        rfmAnalyzer = RFMAnalyzer(self.df)
        rfm = rfmAnalyzer.calculate_rfm()
        churn_risk = rfm[rfm['r_score'].astype(int) ==1]
        return churn_risk

    def low_margin_alert(self):
        summary = self.df.groupby(['category','subcategory']).agg(sales=('sales','sum'),
                                                                  profit=('profit','sum')
                                                                  ).reset_index()
        summary['margin'] = summary['profit'] / summary['sales']
        sales_threshold = summary['sales'].quantile(0.75)
        summary['alert'] = summary.apply(lambda x: 'Low margin alert' if
                                         x['sales'] >= sales_threshold and
                                         x['margin'] < 0.10 else 'Ok',
                                         axis=1)
        return summary

    def add_recommendation(self,alert_type):
        actions ={
            "Declining": "Review recent sales trend and consider a targeted promotion.",
            "Churn Risk": "Contact the customer with a retention offer or personalized message.",
            "Low margin alert": "Review pricing, discount policy, or product cost structure."
        }
        return actions.get(alert_type,"No action needed.")

    def generate_all_alerts(self):
        declining = self.declining_category_3m()
        declining = declining[declining['alert'] == 'Declining'].copy()
        declining['alert_type'] = 'Declining'
        declining['target'] = declining['category'] + ' / ' + declining['subcategory']
        declining['detail'] =(
            'Previous 3M sales: ' + declining['previous3m_sales'].astype(str) + ' | ' +
            'Last 3M sales: ' + declining['last_3m_sales'].astype(str)
        )

        churn = self.calculate_recency_score().copy()
        churn['alert_type'] = 'Churn Risk'
        churn['target'] = churn['customer_id'].astype(str)
        churn['detail'] = 'Recency score is 1'

        low_margin = self.low_margin_alert()
        low_margin = low_margin[low_margin['alert'] == 'Low margin alert'].copy()
        low_margin['alert_type'] = 'Low margin alert'
        low_margin['target'] = low_margin['category'] + ' / ' + low_margin['subcategory']
        low_margin['detail'] = (
            'Sales: ' + low_margin['sales'].astype(str) + ' | ' +
            'Margin: ' + low_margin['margin'].round(2).astype(str)
        )
        all_alerts = pd.concat([
            declining[['alert_type','target','detail']],
            churn[['alert_type','target','detail']],
            low_margin[['alert_type','target','detail']]
        ])
        all_alerts['recommended_action'] = all_alerts['alert_type'].apply(
            self.add_recommendation
        )

        return all_alerts.reset_index(drop=True)













