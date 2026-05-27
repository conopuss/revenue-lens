namespace RevenueLens.Models
{
    public class SegmentResult
    {
        public string Customer_id { get; set; }
        public int Recency { get; set; }
        public int Frequency { get; set; }
        public decimal Monetary { get; set; }
        public int R_Score { get; set; }
        public int F_Score { get; set; }
        public int M_Score { get; set; }
        public string Segment { get; set; }
    }
}
