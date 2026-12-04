"""مولّد تلقائياً — مكتبة oslo_config لـ APL.

مكتبة oslo_config للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية oslo_config، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OSLO_CONFIG_FUNCS = {
    "وسلو_إعداد_أنواع_IP_ادريس": "oslo_config.types.IPAddress",
    "وسلو_إعداد_أنواع_URI": "oslo_config.types.URI",
    "وسلو_إعداد_أنواع_إعداد_نوع": "oslo_config.types.ConfigType",
    "وسلو_إعداد_أنواع_إعداد_نوع_فورمات_ديفاولتس": "oslo_config.types.ConfigType.format_defaults",
    "وسلو_إعداد_أنواع_إعداد_نوع_كوت_تريلينج_اند_ليدينج_سباك": "oslo_config.types.ConfigType.quote_trailing_and_leading_space",
    "وسلو_إعداد_أنواع_بورت": "oslo_config.types.Port",
    "وسلو_إعداد_أنواع_بولين": "oslo_config.types.Boolean",
    "وسلو_إعداد_أنواع_رقم": "oslo_config.types.Number",
    "وسلو_إعداد_أنواع_عشري": "oslo_config.types.Float",
    "وسلو_إعداد_أنواع_قائمة": "oslo_config.types.List",
    "وسلو_إعداد_أنواع_قاموس": "oslo_config.types.Dict",
    "وسلو_إعداد_أنواع_مدى": "oslo_config.types.Range",
    "وسلو_إعداد_أنواع_مولتي_نص": "oslo_config.types.MultiString",
    "وسلو_إعداد_أنواع_مولتي_نص_فورمات_ديفاولتس": "oslo_config.types.MultiString.format_defaults",
    "وسلو_إعداد_أنواع_نص": "oslo_config.types.String",
    "وسلو_إعداد_أنواع_هوست_ادريس": "oslo_config.types.HostAddress",
    "وسلو_إعداد_أنواع_هوست_دومين": "oslo_config.types.HostDomain",
    "وسلو_إعداد_أنواع_هوستنام": "oslo_config.types.Hostname",
    "وسلو_إعداد_أنواع_ينتيجير": "oslo_config.types.Integer",
    "وسلو_إعداد_جينيراتور_تعريب_ريبريسينتير": "oslo_config.generator.i18n_representer",
    "وسلو_إعداد_جينيراتور_جينيرات": "oslo_config.generator.generate",
    "وسلو_إعداد_جينيراتور_ريجيستير_كلي_وبتس": "oslo_config.generator.register_cli_opts",
    "وسلو_إعداد_جينيراتور_عند_حمّل_فيلور_رد_نداء": "oslo_config.generator.on_load_failure_callback",
    "وسلو_إعداد_جينيراتور_مين": "oslo_config.generator.main",
    "وسلو_إعداد_ساورسيس_كونفيجوراتيون_ساورك": "oslo_config.sources.ConfigurationSource",
    "وسلو_إعداد_ساورسيس_كونفيجوراتيون_ساورك_جلب": "oslo_config.sources.ConfigurationSource.get",
    "وسلو_إعداد_ساورسيس_كونفيجوراتيون_ساورك_دريفير": "oslo_config.sources.ConfigurationSourceDriver",
    "وسلو_إعداد_ساورسيس_كونفيجوراتيون_ساورك_دريفير_افتح_ساورك_فروم_وبت_جمّع": "oslo_config.sources.ConfigurationSourceDriver.open_source_from_opt_group",
    "وسلو_إعداد_ساورسيس_كونفيجوراتيون_ساورك_دريفير_قائمة_خيارات_فور_ديسكوفيري": "oslo_config.sources.ConfigurationSourceDriver.list_options_for_discovery",
    "وسلو_إعداد_سفينكسكونفيجين_جينيرات_عينة": "oslo_config.sphinxconfiggen.generate_sample",
    "وسلو_إعداد_سفينكسكونفيجين_سيتوب": "oslo_config.sphinxconfiggen.setup",
    "وسلو_إعداد_سفينكسيكست_إعداد_جمّع": "oslo_config.sphinxext.ConfigGroup",
    "وسلو_إعداد_سفينكسيكست_إعداد_جمّع_X_ريف_رول": "oslo_config.sphinxext.ConfigGroupXRefRole",
    "وسلو_إعداد_سفينكسيكست_إعداد_جمّع_X_ريف_رول_بروسيس_لينك": "oslo_config.sphinxext.ConfigGroupXRefRole.process_link",
    "وسلو_إعداد_سفينكسيكست_إعداد_جمّع_شغّل": "oslo_config.sphinxext.ConfigGroup.run",
    "وسلو_إعداد_سفينكسيكست_إعداد_خيار": "oslo_config.sphinxext.ConfigOption",
    "وسلو_إعداد_سفينكسيكست_إعداد_خيار_أضف_تارجيت_اند_فهرس": "oslo_config.sphinxext.ConfigOption.add_target_and_index",
    "وسلو_إعداد_سفينكسيكست_إعداد_خيار_هاندل_سيجناتور": "oslo_config.sphinxext.ConfigOption.handle_signature",
    "وسلو_إعداد_سفينكسيكست_إعداد_دومين": "oslo_config.sphinxext.ConfigDomain",
    "وسلو_إعداد_سفينكسيكست_إعداد_دومين_ريسولف_كسريف": "oslo_config.sphinxext.ConfigDomain.resolve_xref",
    "وسلو_إعداد_سفينكسيكست_إعداد_دومين_ميرج_دومينداتا": "oslo_config.sphinxext.ConfigDomain.merge_domaindata",
    "وسلو_إعداد_سفينكسيكست_إعداد_وبت_X_ريف_رول": "oslo_config.sphinxext.ConfigOptXRefRole",
    "وسلو_إعداد_سفينكسيكست_إعداد_وبت_X_ريف_رول_بروسيس_لينك": "oslo_config.sphinxext.ConfigOptXRefRole.process_link",
    "وسلو_إعداد_سفينكسيكست_سيتوب": "oslo_config.sphinxext.setup",
    "وسلو_إعداد_سفينكسيكست_شو_خيارات_ديريكتيف": "oslo_config.sphinxext.ShowOptionsDirective",
    "وسلو_إعداد_سفينكسيكست_شو_خيارات_ديريكتيف_شغّل": "oslo_config.sphinxext.ShowOptionsDirective.run",
    "وسلو_إعداد_فاليداتور_حمّل_وبت_بيانات": "oslo_config.validator.load_opt_data",
    "وسلو_إعداد_فاليداتور_مين": "oslo_config.validator.main",
    "وسلو_إعداد_كفج_IP_وبت": "oslo_config.cfg.IPOpt",
    "وسلو_إعداد_كفج_URI_وبت": "oslo_config.cfg.URIOpt",
    "وسلو_إعداد_كفج_إعداد_بارسير": "oslo_config.cfg.ConfigParser",
    "وسلو_إعداد_كفج_إعداد_بارسير_اسيجنمينت": "oslo_config.cfg.ConfigParser.assignment",
    "وسلو_إعداد_كفج_إعداد_بارسير_بارس": "oslo_config.cfg.ConfigParser.parse",
    "وسلو_إعداد_كفج_إعداد_بارسير_بارس_يكسك": "oslo_config.cfg.ConfigParser.parse_exc",
    "وسلو_إعداد_كفج_إعداد_بارسير_جديد_سيكتيون": "oslo_config.cfg.ConfigParser.new_section",
    "وسلو_إعداد_كفج_إعداد_بارسير_خطأ_نو_سيكتيون": "oslo_config.cfg.ConfigParser.error_no_section",
    "وسلو_إعداد_كفج_إعداد_دير_نوت_فاوند_خطأ": "oslo_config.cfg.ConfigDirNotFoundError",
    "وسلو_إعداد_كفج_إعداد_ساورك_قيمة_خطأ": "oslo_config.cfg.ConfigSourceValueError",
    "وسلو_إعداد_كفج_إعداد_فيليس_بيرميسيون_دينيد_خطأ": "oslo_config.cfg.ConfigFilesPermissionDeniedError",
    "وسلو_إعداد_كفج_إعداد_فيليس_نوت_فاوند_خطأ": "oslo_config.cfg.ConfigFilesNotFoundError",
    "وسلو_إعداد_كفج_إعداد_ملف_بارس_خطأ": "oslo_config.cfg.ConfigFileParseError",
    "وسلو_إعداد_كفج_إعداد_ملف_قيمة_خطأ": "oslo_config.cfg.ConfigFileValueError",
    "وسلو_إعداد_كفج_إعداد_وبتس": "oslo_config.cfg.ConfigOpts",
    "وسلو_إعداد_كفج_إعداد_وبتس_امسح": "oslo_config.cfg.ConfigOpts.clear",
    "وسلو_إعداد_كفج_إعداد_وبتس_امسح_افتراضي": "oslo_config.cfg.ConfigOpts.clear_default",
    "وسلو_إعداد_كفج_إعداد_وبتس_امسح_وفيريد": "oslo_config.cfg.ConfigOpts.clear_override",
    "وسلو_إعداد_كفج_إعداد_وبتس_برينت_هيلب": "oslo_config.cfg.ConfigOpts.print_help",
    "وسلو_إعداد_كفج_إعداد_وبتس_برينت_وساج": "oslo_config.cfg.ConfigOpts.print_usage",
    "وسلو_إعداد_كفج_إعداد_وبتس_جد_ملف": "oslo_config.cfg.ConfigOpts.find_file",
    "وسلو_إعداد_كفج_إعداد_وبتس_جلب_لوكاتيون": "oslo_config.cfg.ConfigOpts.get_location",
    "وسلو_إعداد_كفج_إعداد_وبتس_ريجيستير_جمّع": "oslo_config.cfg.ConfigOpts.register_group",
    "وسلو_إعداد_كفج_إعداد_وبتس_ريجيستير_كلي_وبت": "oslo_config.cfg.ConfigOpts.register_cli_opt",
    "وسلو_إعداد_كفج_إعداد_وبتس_ريجيستير_كلي_وبتس": "oslo_config.cfg.ConfigOpts.register_cli_opts",
    "وسلو_إعداد_كفج_إعداد_وبتس_ريجيستير_موتات_هوك": "oslo_config.cfg.ConfigOpts.register_mutate_hook",
    "وسلو_إعداد_كفج_إعداد_وبتس_ريجيستير_وبت": "oslo_config.cfg.ConfigOpts.register_opt",
    "وسلو_إعداد_كفج_إعداد_وبتس_ريجيستير_وبتس": "oslo_config.cfg.ConfigOpts.register_opts",
    "وسلو_إعداد_كفج_إعداد_وبتس_ريسيت": "oslo_config.cfg.ConfigOpts.reset",
    "وسلو_إعداد_كفج_إعداد_وبتس_ريلود_إعداد_فيليس": "oslo_config.cfg.ConfigOpts.reload_config_files",
    "وسلو_إعداد_كفج_إعداد_وبتس_سجل_وبت_قيم": "oslo_config.cfg.ConfigOpts.log_opt_values",
    "وسلو_إعداد_كفج_إعداد_وبتس_سيرياليزاتيون_خطأ": "oslo_config.cfg.ConfigOptsSerializationError",
    "وسلو_إعداد_كفج_إعداد_وبتس_ضبط_افتراضي": "oslo_config.cfg.ConfigOpts.set_default",
    "وسلو_إعداد_كفج_إعداد_وبتس_ضبط_وفيريد": "oslo_config.cfg.ConfigOpts.set_override",
    "وسلو_إعداد_كفج_إعداد_وبتس_قائمة_كل_سيكتيونس": "oslo_config.cfg.ConfigOpts.list_all_sections",
    "وسلو_إعداد_كفج_إعداد_وبتس_موتات_إعداد_فيليس": "oslo_config.cfg.ConfigOpts.mutate_config_files",
    "وسلو_إعداد_كفج_إعداد_وبتس_ونريجيستير_وبت": "oslo_config.cfg.ConfigOpts.unregister_opt",
    "وسلو_إعداد_كفج_إعداد_وبتس_ونريجيستير_وبتس": "oslo_config.cfg.ConfigOpts.unregister_opts",
    "وسلو_إعداد_كفج_إعداد_وبتس_يكسبورت_حالة": "oslo_config.cfg.ConfigOpts.export_state",
    "وسلو_إعداد_كفج_إعداد_وبتس_يمبورت_جمّع": "oslo_config.cfg.ConfigOpts.import_group",
    "وسلو_إعداد_كفج_إعداد_وبتس_يمبورت_حالة": "oslo_config.cfg.ConfigOpts.import_state",
    "وسلو_إعداد_كفج_إعداد_وبتس_يمبورت_وبت": "oslo_config.cfg.ConfigOpts.import_opt",
    "وسلو_إعداد_كفج_ارجس_الريدي_بارسيد_خطأ": "oslo_config.cfg.ArgsAlreadyParsedError",
    "وسلو_إعداد_كفج_افتراضي_قيمة_خطأ": "oslo_config.cfg.DefaultValueError",
    "وسلو_إعداد_كفج_بارس_خطأ": "oslo_config.cfg.ParseError",
    "وسلو_إعداد_كفج_بورت_وبت": "oslo_config.cfg.PortOpt",
    "وسلو_إعداد_كفج_تيمبلات_سوبستيتوتيون_خطأ": "oslo_config.cfg.TemplateSubstitutionError",
    "وسلو_إعداد_كفج_جد_إعداد_ديرس": "oslo_config.cfg.find_config_dirs",
    "وسلو_إعداد_كفج_جد_إعداد_فيليس": "oslo_config.cfg.find_config_files",
    "وسلو_إعداد_كفج_خطأ": "oslo_config.cfg.Error",
    "وسلو_إعداد_كفج_دوبليكات_وبت_خطأ": "oslo_config.cfg.DuplicateOptError",
    "وسلو_إعداد_كفج_ديبريكاتيد_وبت": "oslo_config.cfg.DeprecatedOpt",
    "وسلو_إعداد_كفج_ريكويريد_وبت_خطأ": "oslo_config.cfg.RequiredOptError",
    "وسلو_إعداد_كفج_سوب_كوماند_وبت": "oslo_config.cfg.SubCommandOpt",
    "وسلو_إعداد_كفج_صحيح_وبت": "oslo_config.cfg.IntOpt",
    "وسلو_إعداد_كفج_ضبط_ديفاولتس": "oslo_config.cfg.set_defaults",
    "وسلو_إعداد_كفج_عشري_وبت": "oslo_config.cfg.FloatOpt",
    "وسلو_إعداد_كفج_قائمة_وبت": "oslo_config.cfg.ListOpt",
    "وسلو_إعداد_كفج_قاموس_وبت": "oslo_config.cfg.DictOpt",
    "وسلو_إعداد_كفج_لوكاتيون_معلومات": "oslo_config.cfg.LocationInfo",
    "وسلو_إعداد_كفج_لوكاتيونس": "oslo_config.cfg.Locations",
    "وسلو_إعداد_كفج_منطقي_وبت": "oslo_config.cfg.BoolOpt",
    "وسلو_إعداد_كفج_مولتي_نص_وبت": "oslo_config.cfg.MultiStrOpt",
    "وسلو_إعداد_كفج_مولتي_وبت": "oslo_config.cfg.MultiOpt",
    "وسلو_إعداد_كفج_نص_وبت": "oslo_config.cfg.StrOpt",
    "وسلو_إعداد_كفج_نو_سوتش_جمّع_خطأ": "oslo_config.cfg.NoSuchGroupError",
    "وسلو_إعداد_كفج_نو_سوتش_وبت_خطأ": "oslo_config.cfg.NoSuchOptError",
    "وسلو_إعداد_كفج_نوت_ينيتياليزيد_خطأ": "oslo_config.cfg.NotInitializedError",
    "وسلو_إعداد_كفج_هوست_ادريس_وبت": "oslo_config.cfg.HostAddressOpt",
    "وسلو_إعداد_كفج_هوست_دومين_وبت": "oslo_config.cfg.HostDomainOpt",
    "وسلو_إعداد_كفج_هوستنام_وبت": "oslo_config.cfg.HostnameOpt",
    "وسلو_إعداد_كفج_وبت": "oslo_config.cfg.Opt",
    "وسلو_إعداد_كفج_وبت_جمّع": "oslo_config.cfg.OptGroup",
    "وسلو_إعداد_ينيبارسير_أساس_بارسير": "oslo_config.iniparser.BaseParser",
    "وسلو_إعداد_ينيبارسير_أساس_بارسير_اسيجنمينت": "oslo_config.iniparser.BaseParser.assignment",
    "وسلو_إعداد_ينيبارسير_أساس_بارسير_بارس": "oslo_config.iniparser.BaseParser.parse",
    "وسلو_إعداد_ينيبارسير_أساس_بارسير_جديد_سيكتيون": "oslo_config.iniparser.BaseParser.new_section",
    "وسلو_إعداد_ينيبارسير_أساس_بارسير_خطأ_نو_سيكتيون_اسم": "oslo_config.iniparser.BaseParser.error_no_section_name",
    "وسلو_إعداد_ينيبارسير_أساس_بارسير_خطأ_نو_سيكتيون_نهاية_براكيت": "oslo_config.iniparser.BaseParser.error_no_section_end_bracket",
    "وسلو_إعداد_ينيبارسير_أساس_بارسير_خطأ_ونيكسبيكتيد_كونتينواتيون": "oslo_config.iniparser.BaseParser.error_unexpected_continuation",
    "وسلو_إعداد_ينيبارسير_أساس_بارسير_خطأ_يمبتي_مفتاح": "oslo_config.iniparser.BaseParser.error_empty_key",
    "وسلو_إعداد_ينيبارسير_أساس_بارسير_خطأ_ينفاليد_اسيجنمينت": "oslo_config.iniparser.BaseParser.error_invalid_assignment",
    "وسلو_إعداد_ينيبارسير_أساس_بارسير_كومينت": "oslo_config.iniparser.BaseParser.comment",
    "وسلو_إعداد_ينيبارسير_بارس_خطأ": "oslo_config.iniparser.ParseError",
}

OSLO_CONFIG_CONSTS = {
    "وسلو_إعداد_أنواع_إعداد_نوع_NONE_افتراضي": "oslo_config.types.ConfigType.NONE_DEFAULT",
    "وسلو_إعداد_أنواع_بورت_PORT_MAX": "oslo_config.types.Port.PORT_MAX",
    "وسلو_إعداد_أنواع_بورت_PORT_MIN": "oslo_config.types.Port.PORT_MIN",
    "وسلو_إعداد_أنواع_هوست_دومين_دومين_REGEX": "oslo_config.types.HostDomain.DOMAIN_REGEX",
    "وسلو_إعداد_أنواع_هوستنام_هوستنام_REGEX": "oslo_config.types.Hostname.HOSTNAME_REGEX",
    "وسلو_إعداد_ساورسيس_TYPE_تشيكينج": "oslo_config.sources.TYPE_CHECKING",
}

IMPORT_MODULES = ['oslo_config', 'oslo_config.cfg', 'oslo_config.generator', 'oslo_config.iniparser', 'oslo_config.sources', 'oslo_config.sphinxconfiggen', 'oslo_config.sphinxext', 'oslo_config.types', 'oslo_config.validator']
IMPORT_CHECK = r"(?<![\w.])(?:oslo_config)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OSLO_CONFIG_HELP = [
    "# oslo_config - مكتبة oslo_config للغة APL",
]

_OSLO_CONFIG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _oslo_config_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OSLO_CONFIG_CONSTS:
        return OSLO_CONFIG_CONSTS[word]
    if word in OSLO_CONFIG_FUNCS:
        return OSLO_CONFIG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OSLO_CONFIG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OSLO_CONFIG_TOKEN.sub(_oslo_config_replace, text)
