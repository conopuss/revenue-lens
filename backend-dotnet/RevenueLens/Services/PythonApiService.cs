using RevenueLens.Models;
using System.Text.Json;

namespace RevenueLens.Services
{
    public class PythonApiService:IPythonApiService
    {
        private readonly HttpClient _client;
        public PythonApiService(HttpClient client)
        {
            _client = client;
        }

        
        public async Task<List<ForecastResult>> Forecasts(byte[] fileBytes,string fileName,string contentType, string columnMappingJson)
        {
            using var content = new MultipartFormDataContent();
            using var stream = new MemoryStream(fileBytes);
            var fileContent = new StreamContent(stream);
            fileContent.Headers.ContentType = 
                new System.Net.Http.Headers.MediaTypeHeaderValue(contentType);

            content.Add(fileContent, "file",fileName);
            content.Add(new StringContent(columnMappingJson), "column_mapping");

            var response = await _client.PostAsync("https://revenue-lens.onrender.com/forecast", content);
            response.EnsureSuccessStatusCode();

            var json = await response.Content.ReadAsStringAsync();

            var data = JsonSerializer.Deserialize<List<ForecastResult>>(
                json,
                new JsonSerializerOptions { PropertyNameCaseInsensitive = true }
                );
            return data ?? new List<ForecastResult>();
        }
        public async Task<List<SegmentResult>> Segments(byte[] fileBytes,string fileName,string contentType, string columnMappingJson)
        {
            using var content = new MultipartFormDataContent();
            using var stream = new MemoryStream(fileBytes);
            var fileContent = new StreamContent(stream);
            fileContent.Headers.ContentType =
                new System.Net.Http.Headers.MediaTypeHeaderValue (contentType);

            content.Add(fileContent, "file", fileName);
            content.Add(new StringContent(columnMappingJson), "column_mapping");
            var response = await _client.PostAsync("https://revenue-lens.onrender.com/segmentation", content);
            response.EnsureSuccessStatusCode();

            var json = await response.Content.ReadAsStringAsync();

            var data = JsonSerializer.Deserialize<List<SegmentResult>>(
                json,
                new JsonSerializerOptions { PropertyNameCaseInsensitive = true });
            return data ?? new List<SegmentResult>();
            
        }
        public async Task<List<AlertResult>> Alerts(byte[] fileBytes,string fileName,string contentType, string columnMapJson)
        {
            using var content = new MultipartFormDataContent();
            using var stream = new MemoryStream(fileBytes);
            var fileContent = new StreamContent(stream); 
            fileContent.Headers.ContentType =
                new System.Net.Http.Headers.MediaTypeHeaderValue(contentType);

            content.Add(fileContent, "file",fileName);
            content.Add(new StringContent(columnMapJson), "column_mapping");

            var response = await _client.PostAsync("https://revenue-lens.onrender.com/alerts", content);
            response.EnsureSuccessStatusCode();

            var json = await response.Content.ReadAsStringAsync();

            var data = JsonSerializer.Deserialize<List<AlertResult>>(
                json,
                new JsonSerializerOptions { PropertyNameCaseInsensitive = true}
                );
            
            return data ?? new List<AlertResult>();
        }
    }
}
