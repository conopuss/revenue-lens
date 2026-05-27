using RevenueLens.Models;

namespace RevenueLens.ViewModel
{
    public class DashboardViewModel
    {
        public List<ForecastResult> Forecasts { get; set; }
        public List<SegmentResult> Segments { get; set; }
        public List<AlertResult> Alerts { get; set; }
    }
}
