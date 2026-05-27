import pandas as pd


class RFMAnalyzer:
    def __init__(self,df):
        self.df = df

    def assign_segment(self, row):
        if row['r_score'] == 4 and row['f_score'] >= 3 and row['m_score'] >= 3:
            return 'Champions'
        elif row['r_score'] >= 3 and row['f_score'] >= 3:
            return 'Loyal'
        elif row['r_score'] >= 2 and row['f_score'] >= 3:
            return 'At Risk'
        elif row['r_score'] == 1:
            return 'Churn Risk'
        else:
            return 'Lost'


    def calculate_rfm(self):
        ref_date = self.df['date'].max()

        rfm = self.df.groupby('customer_id').agg(recency=('date',lambda x: (ref_date- x.max()).days),
                                                          frequency=('order_id','nunique'),
                                                 monetary=('sales','sum')).reset_index()

        rfm['r_score'] = pd.qcut(rfm['recency'],q=4,labels=[4,3,2,1])

        rfm['f_score'] = pd.qcut(rfm['frequency'].rank(method='first'),
                                 q=4,labels=[1,2,3,4])
        rfm['m_score'] = pd.qcut(rfm['monetary'],q=4,labels=[1,2,3,4])

        rfm['segment'] = rfm.apply(self.assign_segment, axis=1)

        return rfm[[
            "customer_id",
            "recency",
            "frequency",
            "monetary",
            "r_score",
            "f_score",
            "m_score",
            "segment"
        ]]







