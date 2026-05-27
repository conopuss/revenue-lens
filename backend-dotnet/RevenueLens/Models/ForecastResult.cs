using System.Text.Json.Serialization;

namespace RevenueLens.Models
{
    public class ForecastResult
    {
        [JsonPropertyName("year_month")]
        public string YearMonth { get; set; }
        [JsonPropertyName("forecasted_sales")]
        public double ForecastedSales { get; set; }
    }
}
