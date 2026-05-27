using RevenueLens.Models;

namespace RevenueLens.Services
{
    public interface IPythonApiService
    {
        Task<List<ForecastResult>> Forecasts(byte[] fileBytes, string fileName, string contentType, string columnMappingJson);
        Task<List<SegmentResult>> Segments(byte[] fileBytes, string fileName, string contentType, string columnMappingJson);
        Task<List<AlertResult>> Alerts(byte[] fileBytes, string fileName, string contentType, string columnMappingJson);
    }
}
