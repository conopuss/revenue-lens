using Microsoft.AspNetCore.Mvc;
using RevenueLens.Services;
using RevenueLens.ViewModel;
using System.Text.Json;

namespace RevenueLens.Controllers
{
    public class DashboardController : Controller
    {
        private readonly IPythonApiService _service;
        public DashboardController(IPythonApiService service)
        {
            _service = service;
        }
        public IActionResult Index()
        {

            return View();
        }

   

        [HttpPost]
        public async Task<IActionResult> Dashboard(IFormFile file,
    string dateColumn,
    string salesColumn,
    string customerIdColumn,
    string orderIdColumn,
    string categoryColumn,
    string subcategoryColumn,
    string profitColumn)
        {
            var mapping = new
            {
                date = dateColumn,
                sales = salesColumn,
                customer_id = customerIdColumn,
                order_id = orderIdColumn,
                category = categoryColumn,
                subcategory = subcategoryColumn,
                profit = profitColumn
            };

            try
            {
                var columnMappingJson = JsonSerializer.Serialize(mapping);
                var fileBytes = new byte[file.Length];
                await file.OpenReadStream().ReadAsync(fileBytes, 0, (int)file.Length);
                var fileName = file.FileName;
                var contentType = file.ContentType;
                var VM = new DashboardViewModel
                {
                    Forecasts = await _service.Forecasts(fileBytes, fileName, contentType, columnMappingJson),
                    Segments = await _service.Segments(fileBytes, fileName, contentType, columnMappingJson),
                    Alerts = await _service.Alerts(fileBytes, fileName, contentType, columnMappingJson),
                };
                return View(VM);

            }
            catch (Exception ex)
            {

                TempData["Error"] = ex.Message;
                return RedirectToAction("Index");
            }
         
        }

    }
}
