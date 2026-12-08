"""مولّد تلقائياً — مكتبة openrouter_inspector لـ APL.

مكتبة openrouter_inspector للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية openrouter_inspector، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OPENROUTER_INSPECTOR_FUNCS = {
    "وبينراوتير_ينسبيكتور_ذاكرة_مؤقتة_قائمة_كوماند_ذاكرة_مؤقتة": "openrouter_inspector.cache.ListCommandCache",
    "وبينراوتير_ينسبيكتور_ذاكرة_مؤقتة_قائمة_كوماند_ذاكرة_مؤقتة_جلب_بريفياوس_ريسبونس": "openrouter_inspector.cache.ListCommandCache.get_previous_response",
    "وبينراوتير_ينسبيكتور_ذاكرة_مؤقتة_قائمة_كوماند_ذاكرة_مؤقتة_ستور_ريسبونس": "openrouter_inspector.cache.ListCommandCache.store_response",
    "وبينراوتير_ينسبيكتور_ذاكرة_مؤقتة_قائمة_كوماند_ذاكرة_مؤقتة_كومبار_ريسبونسيس": "openrouter_inspector.cache.ListCommandCache.compare_responses",
    "وبينراوتير_ينسبيكتور_سيرفيسيس_موديل_سيرفيك": "openrouter_inspector.services.ModelService",
    "وبينراوتير_ينسبيكتور_سيرفيسيس_موديل_سيرفيك_جلب_موديل_بروفيديرس": "openrouter_inspector.services.ModelService.get_model_providers",
    "وبينراوتير_ينسبيكتور_سيرفيسيس_موديل_سيرفيك_سيرتش_موديلس": "openrouter_inspector.services.ModelService.search_models",
    "وبينراوتير_ينسبيكتور_سيرفيسيس_موديل_سيرفيك_قائمة_موديلس": "openrouter_inspector.services.ModelService.list_models",
    "وبينراوتير_ينسبيكتور_فورماتيرس_أساس_أساس_فورماتير": "openrouter_inspector.formatters.base.BaseFormatter",
    "وبينراوتير_ينسبيكتور_فورماتيرس_أساس_أساس_فورماتير_فورمات_بروفيديرس": "openrouter_inspector.formatters.base.BaseFormatter.format_providers",
    "وبينراوتير_ينسبيكتور_فورماتيرس_أساس_أساس_فورماتير_فورمات_موديلس": "openrouter_inspector.formatters.base.BaseFormatter.format_models",
    "وبينراوتير_ينسبيكتور_فورماتيرس_تابل_فورماتير_تابل_فورماتير": "openrouter_inspector.formatters.table_formatter.TableFormatter",
    "وبينراوتير_ينسبيكتور_فورماتيرس_تابل_فورماتير_تابل_فورماتير_فورمات_بروفيديرس": "openrouter_inspector.formatters.table_formatter.TableFormatter.format_providers",
    "وبينراوتير_ينسبيكتور_فورماتيرس_تابل_فورماتير_تابل_فورماتير_فورمات_بينتشمارك_نتيجة": "openrouter_inspector.formatters.table_formatter.TableFormatter.format_benchmark_result",
    "وبينراوتير_ينسبيكتور_فورماتيرس_تابل_فورماتير_تابل_فورماتير_فورمات_موديلس": "openrouter_inspector.formatters.table_formatter.TableFormatter.format_models",
    "وبينراوتير_ينسبيكتور_فورماتيرس_جسون_فورماتير_جسون_فورماتير": "openrouter_inspector.formatters.json_formatter.JsonFormatter",
    "وبينراوتير_ينسبيكتور_فورماتيرس_جسون_فورماتير_جسون_فورماتير_فورمات_بروفيديرس": "openrouter_inspector.formatters.json_formatter.JsonFormatter.format_providers",
    "وبينراوتير_ينسبيكتور_فورماتيرس_جسون_فورماتير_جسون_فورماتير_فورمات_موديلس": "openrouter_inspector.formatters.json_formatter.JsonFormatter.format_models",
    "وبينراوتير_ينسبيكتور_كلينت_افتح_راوتير_كلينت": "openrouter_inspector.client.OpenRouterClient",
    "وبينراوتير_ينسبيكتور_كلينت_افتح_راوتير_كلينت_أغلق": "openrouter_inspector.client.OpenRouterClient.close",
    "وبينراوتير_ينسبيكتور_كلينت_افتح_راوتير_كلينت_إنشاء_تشات_كومبليتيون": "openrouter_inspector.client.OpenRouterClient.create_chat_completion",
    "وبينراوتير_ينسبيكتور_كلينت_افتح_راوتير_كلينت_إنشاء_تشات_كومبليتيون_تدفق": "openrouter_inspector.client.OpenRouterClient.create_chat_completion_stream",
    "وبينراوتير_ينسبيكتور_كلينت_افتح_راوتير_كلينت_جلب_موديل_بروفيديرس": "openrouter_inspector.client.OpenRouterClient.get_model_providers",
    "وبينراوتير_ينسبيكتور_كلينت_افتح_راوتير_كلينت_جلب_موديلس": "openrouter_inspector.client.OpenRouterClient.get_models",
    "وبينراوتير_ينسبيكتور_كلينت_افتح_راوتير_كلينت_هيلث_تشيك": "openrouter_inspector.client.OpenRouterClient.health_check",
    "وبينراوتير_ينسبيكتور_كوماندس_أساس_كوماند_أساس_كوماند": "openrouter_inspector.commands.base_command.BaseCommand",
    "وبينراوتير_ينسبيكتور_كوماندس_أساس_كوماند_أساس_كوماند_يكسيكوت": "openrouter_inspector.commands.base_command.BaseCommand.execute",
    "وبينراوتير_ينسبيكتور_كوماندس_بينتشمارك_كوماند_بينتشمارك_كوماند": "openrouter_inspector.commands.benchmark_command.BenchmarkCommand",
    "وبينراوتير_ينسبيكتور_كوماندس_بينتشمارك_كوماند_بينتشمارك_كوماند_يكسيكوت": "openrouter_inspector.commands.benchmark_command.BenchmarkCommand.execute",
    "وبينراوتير_ينسبيكتور_كوماندس_بينتشمارك_كوماند_بينتشمارك_نتيجة": "openrouter_inspector.commands.benchmark_command.BenchmarkResult",
    "وبينراوتير_ينسبيكتور_كوماندس_بينج_كوماند_بينج_كوماند": "openrouter_inspector.commands.ping_command.PingCommand",
    "وبينراوتير_ينسبيكتور_كوماندس_بينج_كوماند_بينج_كوماند_يكسيكوت": "openrouter_inspector.commands.ping_command.PingCommand.execute",
    "وبينراوتير_ينسبيكتور_كوماندس_بينج_كوماند_بينج_نتيجة": "openrouter_inspector.commands.ping_command.PingResult",
    "وبينراوتير_ينسبيكتور_كوماندس_تشيك_كوماند_تشيك_كوماند": "openrouter_inspector.commands.check_command.CheckCommand",
    "وبينراوتير_ينسبيكتور_كوماندس_تشيك_كوماند_تشيك_كوماند_يكسيكوت": "openrouter_inspector.commands.check_command.CheckCommand.execute",
    "وبينراوتير_ينسبيكتور_كوماندس_قائمة_كوماند_قائمة_كوماند": "openrouter_inspector.commands.list_command.ListCommand",
    "وبينراوتير_ينسبيكتور_كوماندس_قائمة_كوماند_قائمة_كوماند_يكسيكوت": "openrouter_inspector.commands.list_command.ListCommand.execute",
    "وبينراوتير_ينسبيكتور_كوماندس_يندبوينتس_كوماند_يندبوينتس_كوماند": "openrouter_inspector.commands.endpoints_command.EndpointsCommand",
    "وبينراوتير_ينسبيكتور_كوماندس_يندبوينتس_كوماند_يندبوينتس_كوماند_يكسيكوت": "openrouter_inspector.commands.endpoints_command.EndpointsCommand.execute",
    "وبينراوتير_ينسبيكتور_موديلس_بروفيدير_ديتيلس": "openrouter_inspector.models.ProviderDetails",
    "وبينراوتير_ينسبيكتور_موديلس_بروفيدير_معلومات": "openrouter_inspector.models.ProviderInfo",
    "وبينراوتير_ينسبيكتور_موديلس_بروفيديرس_ريسبونس": "openrouter_inspector.models.ProvidersResponse",
    "وبينراوتير_ينسبيكتور_موديلس_سيرتش_فيلتيرس": "openrouter_inspector.models.SearchFilters",
    "وبينراوتير_ينسبيكتور_موديلس_سيرتش_فيلتيرس_فاليدات_أدنى_كونتيكست": "openrouter_inspector.models.SearchFilters.validate_min_context",
    "وبينراوتير_ينسبيكتور_موديلس_موديل_معلومات": "openrouter_inspector.models.ModelInfo",
    "وبينراوتير_ينسبيكتور_موديلس_موديل_معلومات_فاليدات_بريسينج": "openrouter_inspector.models.ModelInfo.validate_pricing",
    "وبينراوتير_ينسبيكتور_موديلس_موديلس_ريسبونس": "openrouter_inspector.models.ModelsResponse",
    "وبينراوتير_ينسبيكتور_موديلس_موديلس_ريسبونس_فاليدات_إجمالي_عدد_مطابقات_موديلس": "openrouter_inspector.models.ModelsResponse.validate_total_count_matches_models",
    "وبينراوتير_ينسبيكتور_هاندليرس_بروفيدير_هاندلير_بروفيدير_هاندلير": "openrouter_inspector.handlers.provider_handler.ProviderHandler",
    "وبينراوتير_ينسبيكتور_هاندليرس_بروفيدير_هاندلير_بروفيدير_هاندلير_جلب_اكتيف_بروفيدير_كاونتس": "openrouter_inspector.handlers.provider_handler.ProviderHandler.get_active_provider_counts",
    "وبينراوتير_ينسبيكتور_هاندليرس_بروفيدير_هاندلير_بروفيدير_هاندلير_جلب_موديل_بروفيديرس": "openrouter_inspector.handlers.provider_handler.ProviderHandler.get_model_providers",
    "وبينراوتير_ينسبيكتور_هاندليرس_بروفيدير_هاندلير_بروفيدير_هاندلير_رتّب_موديلس_حسب_بروفيدير_عدد": "openrouter_inspector.handlers.provider_handler.ProviderHandler.sort_models_by_provider_count",
    "وبينراوتير_ينسبيكتور_هاندليرس_بروفيدير_هاندلير_بروفيدير_هاندلير_يكستراكت_موديلس_اند_كاونتس": "openrouter_inspector.handlers.provider_handler.ProviderHandler.extract_models_and_counts",
    "وبينراوتير_ينسبيكتور_هاندليرس_موديل_هاندلير_موديل_هاندلير": "openrouter_inspector.handlers.model_handler.ModelHandler",
    "وبينراوتير_ينسبيكتور_هاندليرس_موديل_هاندلير_موديل_هاندلير_سيرتش_موديلس": "openrouter_inspector.handlers.model_handler.ModelHandler.search_models",
    "وبينراوتير_ينسبيكتور_هاندليرس_موديل_هاندلير_موديل_هاندلير_صفّي_موديلس_حسب_كويري": "openrouter_inspector.handlers.model_handler.ModelHandler.filter_models_by_query",
    "وبينراوتير_ينسبيكتور_هاندليرس_موديل_هاندلير_موديل_هاندلير_قائمة_موديلس": "openrouter_inspector.handlers.model_handler.ModelHandler.list_models",
    "وبينراوتير_ينسبيكتور_هاندليرس_يندبوينت_هاندلير_يندبوينت_هاندلير": "openrouter_inspector.handlers.endpoint_handler.EndpointHandler",
    "وبينراوتير_ينسبيكتور_هاندليرس_يندبوينت_هاندلير_يندبوينت_هاندلير_رتّب_يندبوينتس": "openrouter_inspector.handlers.endpoint_handler.EndpointHandler.sort_endpoints",
    "وبينراوتير_ينسبيكتور_هاندليرس_يندبوينت_هاندلير_يندبوينت_هاندلير_ريسولف_اند_فيتش_يندبوينتس": "openrouter_inspector.handlers.endpoint_handler.EndpointHandler.resolve_and_fetch_endpoints",
    "وبينراوتير_ينسبيكتور_هاندليرس_يندبوينت_هاندلير_يندبوينت_هاندلير_صفّي_يندبوينتس": "openrouter_inspector.handlers.endpoint_handler.EndpointHandler.filter_endpoints",
    "وبينراوتير_ينسبيكتور_وتيلس_إنشاء_كوماند_ديبيندينسيس": "openrouter_inspector.utils.create_command_dependencies",
    "وبينراوتير_ينسبيكتور_وتيلس_بارس_كوانتيزاتيون_بيتس": "openrouter_inspector.utils.parse_quantization_bits",
    "وبينراوتير_ينسبيكتور_وتيلس_بارس_كونتيكست_ثريشولد": "openrouter_inspector.utils.parse_context_threshold",
    "وبينراوتير_ينسبيكتور_وتيلس_تشيك_باراميتير_سوبورت": "openrouter_inspector.utils.check_parameter_support",
    "وبينراوتير_ينسبيكتور_وتيلس_كونفيجور_تسجيل": "openrouter_inspector.utils.configure_logging",
    "وبينراوتير_ينسبيكتور_وتيلس_نورماليز_نص": "openrouter_inspector.utils.normalize_string",
    "وبينراوتير_ينسبيكتور_يكسيبتيونس_API_خطأ": "openrouter_inspector.exceptions.APIError",
    "وبينراوتير_ينسبيكتور_يكسيبتيونس_افتح_راوتير_خطأ": "openrouter_inspector.exceptions.OpenRouterError",
    "وبينراوتير_ينسبيكتور_يكسيبتيونس_اوثينتيكاتيون_خطأ": "openrouter_inspector.exceptions.AuthenticationError",
    "وبينراوتير_ينسبيكتور_يكسيبتيونس_فاليداتيون_خطأ": "openrouter_inspector.exceptions.ValidationError",
    "وبينراوتير_ينسبيكتور_يكسيبتيونس_معدل_حد_خطأ": "openrouter_inspector.exceptions.RateLimitError",
}

OPENROUTER_INSPECTOR_CONSTS = {
    "وبينراوتير_ينسبيكتور_سيرفيسيس_TYPE_تشيكينج": "openrouter_inspector.services.TYPE_CHECKING",
}

IMPORT_MODULES = ['openrouter_inspector', 'openrouter_inspector.cache', 'openrouter_inspector.cli', 'openrouter_inspector.client', 'openrouter_inspector.commands.base_command', 'openrouter_inspector.commands.benchmark_command', 'openrouter_inspector.commands.check_command', 'openrouter_inspector.commands.endpoints_command', 'openrouter_inspector.commands.list_command', 'openrouter_inspector.commands.ping_command', 'openrouter_inspector.exceptions', 'openrouter_inspector.formatters.base', 'openrouter_inspector.formatters.json_formatter', 'openrouter_inspector.formatters.table_formatter', 'openrouter_inspector.handlers.endpoint_handler', 'openrouter_inspector.handlers.model_handler', 'openrouter_inspector.handlers.provider_handler', 'openrouter_inspector.models', 'openrouter_inspector.services', 'openrouter_inspector.utils']
IMPORT_CHECK = r"(?<![\w.])(?:openrouter_inspector)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OPENROUTER_INSPECTOR_HELP = [
    "# openrouter_inspector - مكتبة openrouter_inspector للغة APL",
]

_OPENROUTER_INSPECTOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _openrouter_inspector_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OPENROUTER_INSPECTOR_CONSTS:
        return OPENROUTER_INSPECTOR_CONSTS[word]
    if word in OPENROUTER_INSPECTOR_FUNCS:
        return OPENROUTER_INSPECTOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OPENROUTER_INSPECTOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OPENROUTER_INSPECTOR_TOKEN.sub(_openrouter_inspector_replace, text)
