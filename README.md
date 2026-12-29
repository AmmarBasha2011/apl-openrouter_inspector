Last updated: 2026-12-08

# مكتبة openrouter_inspector للغة APL

مكتبة openrouter_inspector للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `openrouter_inspector`.

## التثبيت

```
عمار مكتبة تحميل openrouter_inspector
```

أو من داخل مشروعك:

```apl
استورد openrouter_inspector
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `openrouter_inspector`، فلازم تكون متسطبة:

```
pip install openrouter-inspector
```

## الكلمات اللي بتضيفها

**73 عنصراً عربياً** (الدوال: 72، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وبينراوتير_ينسبيكتور_ذاكرة_مؤقتة_قائمة_كوماند_ذاكرة_مؤقتة` | `openrouter_inspector.cache.ListCommandCache` | دالة |
| `وبينراوتير_ينسبيكتور_ذاكرة_مؤقتة_قائمة_كوماند_ذاكرة_مؤقتة_جلب_بريفياوس_ريسبونس` | `openrouter_inspector.cache.ListCommandCache.get_previous_response` | دالة |
| `وبينراوتير_ينسبيكتور_ذاكرة_مؤقتة_قائمة_كوماند_ذاكرة_مؤقتة_ستور_ريسبونس` | `openrouter_inspector.cache.ListCommandCache.store_response` | دالة |
| `وبينراوتير_ينسبيكتور_ذاكرة_مؤقتة_قائمة_كوماند_ذاكرة_مؤقتة_كومبار_ريسبونسيس` | `openrouter_inspector.cache.ListCommandCache.compare_responses` | دالة |
| `وبينراوتير_ينسبيكتور_سيرفيسيس_موديل_سيرفيك` | `openrouter_inspector.services.ModelService` | دالة |
| `وبينراوتير_ينسبيكتور_سيرفيسيس_موديل_سيرفيك_جلب_موديل_بروفيديرس` | `openrouter_inspector.services.ModelService.get_model_providers` | دالة |
| `وبينراوتير_ينسبيكتور_سيرفيسيس_موديل_سيرفيك_سيرتش_موديلس` | `openrouter_inspector.services.ModelService.search_models` | دالة |
| `وبينراوتير_ينسبيكتور_سيرفيسيس_موديل_سيرفيك_قائمة_موديلس` | `openrouter_inspector.services.ModelService.list_models` | دالة |
| `وبينراوتير_ينسبيكتور_فورماتيرس_أساس_أساس_فورماتير` | `openrouter_inspector.formatters.base.BaseFormatter` | دالة |
| `وبينراوتير_ينسبيكتور_فورماتيرس_أساس_أساس_فورماتير_فورمات_بروفيديرس` | `openrouter_inspector.formatters.base.BaseFormatter.format_providers` | دالة |
| `وبينراوتير_ينسبيكتور_فورماتيرس_أساس_أساس_فورماتير_فورمات_موديلس` | `openrouter_inspector.formatters.base.BaseFormatter.format_models` | دالة |
| `وبينراوتير_ينسبيكتور_فورماتيرس_تابل_فورماتير_تابل_فورماتير` | `openrouter_inspector.formatters.table_formatter.TableFormatter` | دالة |
| `وبينراوتير_ينسبيكتور_فورماتيرس_تابل_فورماتير_تابل_فورماتير_فورمات_بروفيديرس` | `openrouter_inspector.formatters.table_formatter.TableFormatter.format_providers` | دالة |
| `وبينراوتير_ينسبيكتور_فورماتيرس_تابل_فورماتير_تابل_فورماتير_فورمات_بينتشمارك_نتيجة` | `openrouter_inspector.formatters.table_formatter.TableFormatter.format_benchmark_result` | دالة |
| `وبينراوتير_ينسبيكتور_فورماتيرس_تابل_فورماتير_تابل_فورماتير_فورمات_موديلس` | `openrouter_inspector.formatters.table_formatter.TableFormatter.format_models` | دالة |
| `وبينراوتير_ينسبيكتور_فورماتيرس_جسون_فورماتير_جسون_فورماتير` | `openrouter_inspector.formatters.json_formatter.JsonFormatter` | دالة |
| `وبينراوتير_ينسبيكتور_فورماتيرس_جسون_فورماتير_جسون_فورماتير_فورمات_بروفيديرس` | `openrouter_inspector.formatters.json_formatter.JsonFormatter.format_providers` | دالة |
| `وبينراوتير_ينسبيكتور_فورماتيرس_جسون_فورماتير_جسون_فورماتير_فورمات_موديلس` | `openrouter_inspector.formatters.json_formatter.JsonFormatter.format_models` | دالة |
| `وبينراوتير_ينسبيكتور_كلينت_افتح_راوتير_كلينت` | `openrouter_inspector.client.OpenRouterClient` | دالة |
| `وبينراوتير_ينسبيكتور_كلينت_افتح_راوتير_كلينت_أغلق` | `openrouter_inspector.client.OpenRouterClient.close` | دالة |
| `وبينراوتير_ينسبيكتور_كلينت_افتح_راوتير_كلينت_إنشاء_تشات_كومبليتيون` | `openrouter_inspector.client.OpenRouterClient.create_chat_completion` | دالة |
| `وبينراوتير_ينسبيكتور_كلينت_افتح_راوتير_كلينت_إنشاء_تشات_كومبليتيون_تدفق` | `openrouter_inspector.client.OpenRouterClient.create_chat_completion_stream` | دالة |
| `وبينراوتير_ينسبيكتور_كلينت_افتح_راوتير_كلينت_جلب_موديل_بروفيديرس` | `openrouter_inspector.client.OpenRouterClient.get_model_providers` | دالة |
| `وبينراوتير_ينسبيكتور_كلينت_افتح_راوتير_كلينت_جلب_موديلس` | `openrouter_inspector.client.OpenRouterClient.get_models` | دالة |
| `وبينراوتير_ينسبيكتور_كلينت_افتح_راوتير_كلينت_هيلث_تشيك` | `openrouter_inspector.client.OpenRouterClient.health_check` | دالة |
| `وبينراوتير_ينسبيكتور_كوماندس_أساس_كوماند_أساس_كوماند` | `openrouter_inspector.commands.base_command.BaseCommand` | دالة |
| `وبينراوتير_ينسبيكتور_كوماندس_أساس_كوماند_أساس_كوماند_يكسيكوت` | `openrouter_inspector.commands.base_command.BaseCommand.execute` | دالة |
| `وبينراوتير_ينسبيكتور_كوماندس_بينتشمارك_كوماند_بينتشمارك_كوماند` | `openrouter_inspector.commands.benchmark_command.BenchmarkCommand` | دالة |
| `وبينراوتير_ينسبيكتور_كوماندس_بينتشمارك_كوماند_بينتشمارك_كوماند_يكسيكوت` | `openrouter_inspector.commands.benchmark_command.BenchmarkCommand.execute` | دالة |
| `وبينراوتير_ينسبيكتور_كوماندس_بينتشمارك_كوماند_بينتشمارك_نتيجة` | `openrouter_inspector.commands.benchmark_command.BenchmarkResult` | دالة |
| `وبينراوتير_ينسبيكتور_كوماندس_بينج_كوماند_بينج_كوماند` | `openrouter_inspector.commands.ping_command.PingCommand` | دالة |
| `وبينراوتير_ينسبيكتور_كوماندس_بينج_كوماند_بينج_كوماند_يكسيكوت` | `openrouter_inspector.commands.ping_command.PingCommand.execute` | دالة |
| `وبينراوتير_ينسبيكتور_كوماندس_بينج_كوماند_بينج_نتيجة` | `openrouter_inspector.commands.ping_command.PingResult` | دالة |
| `وبينراوتير_ينسبيكتور_كوماندس_تشيك_كوماند_تشيك_كوماند` | `openrouter_inspector.commands.check_command.CheckCommand` | دالة |
| `وبينراوتير_ينسبيكتور_كوماندس_تشيك_كوماند_تشيك_كوماند_يكسيكوت` | `openrouter_inspector.commands.check_command.CheckCommand.execute` | دالة |
| `وبينراوتير_ينسبيكتور_كوماندس_قائمة_كوماند_قائمة_كوماند` | `openrouter_inspector.commands.list_command.ListCommand` | دالة |
| `وبينراوتير_ينسبيكتور_كوماندس_قائمة_كوماند_قائمة_كوماند_يكسيكوت` | `openrouter_inspector.commands.list_command.ListCommand.execute` | دالة |
| `وبينراوتير_ينسبيكتور_كوماندس_يندبوينتس_كوماند_يندبوينتس_كوماند` | `openrouter_inspector.commands.endpoints_command.EndpointsCommand` | دالة |
| `وبينراوتير_ينسبيكتور_كوماندس_يندبوينتس_كوماند_يندبوينتس_كوماند_يكسيكوت` | `openrouter_inspector.commands.endpoints_command.EndpointsCommand.execute` | دالة |
| `وبينراوتير_ينسبيكتور_موديلس_بروفيدير_ديتيلس` | `openrouter_inspector.models.ProviderDetails` | دالة |
| `وبينراوتير_ينسبيكتور_موديلس_بروفيدير_معلومات` | `openrouter_inspector.models.ProviderInfo` | دالة |
| `وبينراوتير_ينسبيكتور_موديلس_بروفيديرس_ريسبونس` | `openrouter_inspector.models.ProvidersResponse` | دالة |
| `وبينراوتير_ينسبيكتور_موديلس_سيرتش_فيلتيرس` | `openrouter_inspector.models.SearchFilters` | دالة |
| `وبينراوتير_ينسبيكتور_موديلس_سيرتش_فيلتيرس_فاليدات_أدنى_كونتيكست` | `openrouter_inspector.models.SearchFilters.validate_min_context` | دالة |
| `وبينراوتير_ينسبيكتور_موديلس_موديل_معلومات` | `openrouter_inspector.models.ModelInfo` | دالة |
| `وبينراوتير_ينسبيكتور_موديلس_موديل_معلومات_فاليدات_بريسينج` | `openrouter_inspector.models.ModelInfo.validate_pricing` | دالة |
| `وبينراوتير_ينسبيكتور_موديلس_موديلس_ريسبونس` | `openrouter_inspector.models.ModelsResponse` | دالة |
| `وبينراوتير_ينسبيكتور_موديلس_موديلس_ريسبونس_فاليدات_إجمالي_عدد_مطابقات_موديلس` | `openrouter_inspector.models.ModelsResponse.validate_total_count_matches_models` | دالة |
| `وبينراوتير_ينسبيكتور_هاندليرس_بروفيدير_هاندلير_بروفيدير_هاندلير` | `openrouter_inspector.handlers.provider_handler.ProviderHandler` | دالة |
| `وبينراوتير_ينسبيكتور_هاندليرس_بروفيدير_هاندلير_بروفيدير_هاندلير_جلب_اكتيف_بروفيدير_كاونتس` | `openrouter_inspector.handlers.provider_handler.ProviderHandler.get_active_provider_counts` | دالة |
| `وبينراوتير_ينسبيكتور_هاندليرس_بروفيدير_هاندلير_بروفيدير_هاندلير_جلب_موديل_بروفيديرس` | `openrouter_inspector.handlers.provider_handler.ProviderHandler.get_model_providers` | دالة |
| `وبينراوتير_ينسبيكتور_هاندليرس_بروفيدير_هاندلير_بروفيدير_هاندلير_رتّب_موديلس_حسب_بروفيدير_عدد` | `openrouter_inspector.handlers.provider_handler.ProviderHandler.sort_models_by_provider_count` | دالة |
| `وبينراوتير_ينسبيكتور_هاندليرس_بروفيدير_هاندلير_بروفيدير_هاندلير_يكستراكت_موديلس_اند_كاونتس` | `openrouter_inspector.handlers.provider_handler.ProviderHandler.extract_models_and_counts` | دالة |
| `وبينراوتير_ينسبيكتور_هاندليرس_موديل_هاندلير_موديل_هاندلير` | `openrouter_inspector.handlers.model_handler.ModelHandler` | دالة |
| `وبينراوتير_ينسبيكتور_هاندليرس_موديل_هاندلير_موديل_هاندلير_سيرتش_موديلس` | `openrouter_inspector.handlers.model_handler.ModelHandler.search_models` | دالة |
| `وبينراوتير_ينسبيكتور_هاندليرس_موديل_هاندلير_موديل_هاندلير_صفّي_موديلس_حسب_كويري` | `openrouter_inspector.handlers.model_handler.ModelHandler.filter_models_by_query` | دالة |
| `وبينراوتير_ينسبيكتور_هاندليرس_موديل_هاندلير_موديل_هاندلير_قائمة_موديلس` | `openrouter_inspector.handlers.model_handler.ModelHandler.list_models` | دالة |
| `وبينراوتير_ينسبيكتور_هاندليرس_يندبوينت_هاندلير_يندبوينت_هاندلير` | `openrouter_inspector.handlers.endpoint_handler.EndpointHandler` | دالة |
| `وبينراوتير_ينسبيكتور_هاندليرس_يندبوينت_هاندلير_يندبوينت_هاندلير_رتّب_يندبوينتس` | `openrouter_inspector.handlers.endpoint_handler.EndpointHandler.sort_endpoints` | دالة |
| `وبينراوتير_ينسبيكتور_هاندليرس_يندبوينت_هاندلير_يندبوينت_هاندلير_ريسولف_اند_فيتش_يندبوينتس` | `openrouter_inspector.handlers.endpoint_handler.EndpointHandler.resolve_and_fetch_endpoints` | دالة |
| `وبينراوتير_ينسبيكتور_هاندليرس_يندبوينت_هاندلير_يندبوينت_هاندلير_صفّي_يندبوينتس` | `openrouter_inspector.handlers.endpoint_handler.EndpointHandler.filter_endpoints` | دالة |
| `وبينراوتير_ينسبيكتور_وتيلس_إنشاء_كوماند_ديبيندينسيس` | `openrouter_inspector.utils.create_command_dependencies` | دالة |
| `وبينراوتير_ينسبيكتور_وتيلس_بارس_كوانتيزاتيون_بيتس` | `openrouter_inspector.utils.parse_quantization_bits` | دالة |
| `وبينراوتير_ينسبيكتور_وتيلس_بارس_كونتيكست_ثريشولد` | `openrouter_inspector.utils.parse_context_threshold` | دالة |
| `وبينراوتير_ينسبيكتور_وتيلس_تشيك_باراميتير_سوبورت` | `openrouter_inspector.utils.check_parameter_support` | دالة |
| `وبينراوتير_ينسبيكتور_وتيلس_كونفيجور_تسجيل` | `openrouter_inspector.utils.configure_logging` | دالة |
| `وبينراوتير_ينسبيكتور_وتيلس_نورماليز_نص` | `openrouter_inspector.utils.normalize_string` | دالة |
| `وبينراوتير_ينسبيكتور_يكسيبتيونس_API_خطأ` | `openrouter_inspector.exceptions.APIError` | دالة |
| `وبينراوتير_ينسبيكتور_يكسيبتيونس_افتح_راوتير_خطأ` | `openrouter_inspector.exceptions.OpenRouterError` | دالة |
| `وبينراوتير_ينسبيكتور_يكسيبتيونس_اوثينتيكاتيون_خطأ` | `openrouter_inspector.exceptions.AuthenticationError` | دالة |
| `وبينراوتير_ينسبيكتور_يكسيبتيونس_فاليداتيون_خطأ` | `openrouter_inspector.exceptions.ValidationError` | دالة |
| `وبينراوتير_ينسبيكتور_يكسيبتيونس_معدل_حد_خطأ` | `openrouter_inspector.exceptions.RateLimitError` | دالة |
| `وبينراوتير_ينسبيكتور_سيرفيسيس_TYPE_تشيكينج` | `openrouter_inspector.services.TYPE_CHECKING` | ثابت |
