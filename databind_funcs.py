"""مولّد تلقائياً — مكتبة databind لـ APL.

مكتبة databind للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية databind، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DATABIND_FUNCS = {
    "داتابيند_جسون_جلب_وبجيكت_مابير": "databind.json.get_object_mapper",
    "داتابيند_جسون_حمّل": "databind.json.load",
    "داتابيند_جسون_دومبس": "databind.json.dumps",
    "داتابيند_جسون_سيتينجس_جسون_كونفيرتير": "databind.json.settings.JsonConverter",
    "داتابيند_جسون_سيتينجس_جسون_كونفيرتير_وسينج_كلاسميثودس": "databind.json.settings.JsonConverter.using_classmethods",
    "داتابيند_جسون_سيتينجس_كونفيرتير_سوبلير": "databind.json.settings.ConverterSupplier",
    "داتابيند_جسون_فرّغ": "databind.json.dump",
    "داتابيند_جسون_كونفيرتيرس_أي_كونفيرتير": "databind.json.converters.AnyConverter",
    "داتابيند_جسون_كونفيرتيرس_أي_كونفيرتير_كونفيرت": "databind.json.converters.AnyConverter.convert",
    "داتابيند_جسون_كونفيرتيرس_اتحاد_كونفيرتير": "databind.json.converters.UnionConverter",
    "داتابيند_جسون_كونفيرتيرس_اتحاد_كونفيرتير_كونفيرت": "databind.json.converters.UnionConverter.convert",
    "داتابيند_جسون_كونفيرتيرس_بلين_داتاتيب_كونفيرتير": "databind.json.converters.PlainDatatypeConverter",
    "داتابيند_جسون_كونفيرتيرس_بلين_داتاتيب_كونفيرتير_كونفيرت": "databind.json.converters.PlainDatatypeConverter.convert",
    "داتابيند_جسون_كونفيرتيرس_تاريخ_ووقت_كونفيرتير": "databind.json.converters.DatetimeConverter",
    "داتابيند_جسون_كونفيرتيرس_تاريخ_ووقت_كونفيرتير_كونفيرت": "databind.json.converters.DatetimeConverter.convert",
    "داتابيند_جسون_كونفيرتيرس_ديسيمال_كونفيرتير": "databind.json.converters.DecimalConverter",
    "داتابيند_جسون_كونفيرتيرس_ديسيمال_كونفيرتير_كونفيرت": "databind.json.converters.DecimalConverter.convert",
    "داتابيند_جسون_كونفيرتيرس_سترينجيفي_كونفيرتير": "databind.json.converters.StringifyConverter",
    "داتابيند_جسون_كونفيرتيرس_سترينجيفي_كونفيرتير_كونفيرت": "databind.json.converters.StringifyConverter.convert",
    "داتابيند_جسون_كونفيرتيرس_ستشيما_كونفيرتير": "databind.json.converters.SchemaConverter",
    "داتابيند_جسون_كونفيرتيرس_ستشيما_كونفيرتير_ديسيرياليز": "databind.json.converters.SchemaConverter.deserialize",
    "داتابيند_جسون_كونفيرتيرس_ستشيما_كونفيرتير_ديسيرياليز_فروم_ستشيما": "databind.json.converters.SchemaConverter.deserialize_from_schema",
    "داتابيند_جسون_كونفيرتيرس_ستشيما_كونفيرتير_سيرياليز": "databind.json.converters.SchemaConverter.serialize",
    "داتابيند_جسون_كونفيرتيرس_ستشيما_كونفيرتير_سيرياليز_فروم_ستشيما": "databind.json.converters.SchemaConverter.serialize_from_schema",
    "داتابيند_جسون_كونفيرتيرس_كوليكتيون_كونفيرتير": "databind.json.converters.CollectionConverter",
    "داتابيند_جسون_كونفيرتيرس_كوليكتيون_كونفيرتير_كونفيرت": "databind.json.converters.CollectionConverter.convert",
    "داتابيند_جسون_كونفيرتيرس_ليتيرال_كونفيرتير": "databind.json.converters.LiteralConverter",
    "داتابيند_جسون_كونفيرتيرس_ليتيرال_كونفيرتير_كونفيرت": "databind.json.converters.LiteralConverter.convert",
    "داتابيند_جسون_كونفيرتيرس_مابينج_كونفيرتير": "databind.json.converters.MappingConverter",
    "داتابيند_جسون_كونفيرتيرس_مابينج_كونفيرتير_كونفيرت": "databind.json.converters.MappingConverter.convert",
    "داتابيند_جسون_كونفيرتيرس_وبتيونال_كونفيرتير": "databind.json.converters.OptionalConverter",
    "داتابيند_جسون_كونفيرتيرس_وبتيونال_كونفيرتير_كونفيرت": "databind.json.converters.OptionalConverter.convert",
    "داتابيند_جسون_كونفيرتيرس_ينوم_كونفيرتير": "databind.json.converters.EnumConverter",
    "داتابيند_جسون_كونفيرتيرس_ينوم_كونفيرتير_كونفيرت": "databind.json.converters.EnumConverter.convert",
    "داتابيند_جسون_لودس": "databind.json.loads",
    "داتابيند_جسون_مودول_جسون_كونفيرتير_سوبورت": "databind.json.module.JsonConverterSupport",
    "داتابيند_جسون_مودول_جسون_كونفيرتير_سوبورت_جلب_كونفيرتيرس": "databind.json.module.JsonConverterSupport.get_converters",
    "داتابيند_جسون_مودول_جسون_مودول": "databind.json.module.JsonModule",
    "داتابيند_كور_اتحاد_اتحاد_ميمبيرس": "databind.core.union.UnionMembers",
    "داتابيند_كور_اتحاد_اتحاد_ميمبيرس_جلب_نوع_حسب_يد": "databind.core.union.UnionMembers.get_type_by_id",
    "داتابيند_كور_اتحاد_اتحاد_ميمبيرس_جلب_نوع_يد": "databind.core.union.UnionMembers.get_type_id",
    "داتابيند_كور_اتحاد_اتحاد_ميمبيرس_جلب_نوع_يد_فور_قيمة": "databind.core.union.UnionMembers.get_type_id_for_value",
    "داتابيند_كور_اتحاد_اتحاد_ميمبيرس_جلب_نوع_يدس": "databind.core.union.UnionMembers.get_type_ids",
    "داتابيند_كور_اتحاد_تكرار_ينتري_بوينتس": "databind.core.union.iter_entry_points",
    "داتابيند_كور_اتحاد_ستاتيك_اتحاد_ميمبيرس": "databind.core.union.StaticUnionMembers",
    "داتابيند_كور_اتحاد_ستاتيك_اتحاد_ميمبيرس_جلب_نوع_حسب_يد": "databind.core.union.StaticUnionMembers.get_type_by_id",
    "داتابيند_كور_اتحاد_ستاتيك_اتحاد_ميمبيرس_جلب_نوع_يد": "databind.core.union.StaticUnionMembers.get_type_id",
    "داتابيند_كور_اتحاد_ستاتيك_اتحاد_ميمبيرس_جلب_نوع_يد_فور_قيمة": "databind.core.union.StaticUnionMembers.get_type_id_for_value",
    "داتابيند_كور_اتحاد_ستاتيك_اتحاد_ميمبيرس_جلب_نوع_يدس": "databind.core.union.StaticUnionMembers.get_type_ids",
    "داتابيند_كور_اتحاد_ستاتيك_اتحاد_ميمبيرس_ريجيستير": "databind.core.union.StaticUnionMembers.register",
    "داتابيند_كور_اتحاد_سلسلة_اتحاد_ميمبيرس": "databind.core.union.ChainUnionMembers",
    "داتابيند_كور_اتحاد_سلسلة_اتحاد_ميمبيرس_جلب_نوع_حسب_يد": "databind.core.union.ChainUnionMembers.get_type_by_id",
    "داتابيند_كور_اتحاد_سلسلة_اتحاد_ميمبيرس_جلب_نوع_يد": "databind.core.union.ChainUnionMembers.get_type_id",
    "داتابيند_كور_اتحاد_سلسلة_اتحاد_ميمبيرس_جلب_نوع_يد_فور_قيمة": "databind.core.union.ChainUnionMembers.get_type_id_for_value",
    "داتابيند_كور_اتحاد_سلسلة_اتحاد_ميمبيرس_جلب_نوع_يدس": "databind.core.union.ChainUnionMembers.get_type_ids",
    "داتابيند_كور_اتحاد_يمبورت_اتحاد_ميمبيرس": "databind.core.union.ImportUnionMembers",
    "داتابيند_كور_اتحاد_يمبورت_اتحاد_ميمبيرس_جلب_نوع_حسب_يد": "databind.core.union.ImportUnionMembers.get_type_by_id",
    "داتابيند_كور_اتحاد_يمبورت_اتحاد_ميمبيرس_جلب_نوع_يد": "databind.core.union.ImportUnionMembers.get_type_id",
    "داتابيند_كور_اتحاد_يمبورت_اتحاد_ميمبيرس_جلب_نوع_يدس": "databind.core.union.ImportUnionMembers.get_type_ids",
    "داتابيند_كور_اتحاد_ينتريبوينت_اتحاد_ميمبيرس": "databind.core.union.EntrypointUnionMembers",
    "داتابيند_كور_اتحاد_ينتريبوينت_اتحاد_ميمبيرس_جلب_نوع_حسب_يد": "databind.core.union.EntrypointUnionMembers.get_type_by_id",
    "داتابيند_كور_اتحاد_ينتريبوينت_اتحاد_ميمبيرس_جلب_نوع_يد": "databind.core.union.EntrypointUnionMembers.get_type_id",
    "داتابيند_كور_اتحاد_ينتريبوينت_اتحاد_ميمبيرس_جلب_نوع_يدس": "databind.core.union.EntrypointUnionMembers.get_type_ids",
    "داتابيند_كور_داتاكلاسيس_داتاكلاس": "databind.core.dataclasses.dataclass",
    "داتابيند_كور_داتاكلاسيس_فيلد": "databind.core.dataclasses.field",
    "داتابيند_كور_ستشيما_جلب_فيلدس_يكسبانديد": "databind.core.schema.get_fields_expanded",
    "داتابيند_كور_ستشيما_ستشيما": "databind.core.schema.Schema",
    "داتابيند_كور_ستشيما_فيلد": "databind.core.schema.Field",
    "داتابيند_كور_ستشيما_فيلد_جلب_افتراضي": "databind.core.schema.Field.get_default",
    "داتابيند_كور_ستشيما_فيلد_يملك_افتراضي": "databind.core.schema.Field.has_default",
    "داتابيند_كور_ستشيما_كونفيرت_إلى_ستشيما": "databind.core.schema.convert_to_schema",
    "داتابيند_كور_ستشيما_كونفيرت_تيبيد_قاموس_إلى_ستشيما": "databind.core.schema.convert_typed_dict_to_schema",
    "داتابيند_كور_ستشيما_كونفيرت_داتاكلاس_إلى_ستشيما": "databind.core.schema.convert_dataclass_to_schema",
    "داتابيند_كور_سيتينجس_اتحاد": "databind.core.settings.Union",
    "داتابيند_كور_سيتينجس_اتحاد_ريجيستير": "databind.core.settings.Union.register",
    "داتابيند_كور_سيتينجس_اتحاد_يمبورت": "databind.core.settings.Union.import_",
    "داتابيند_كور_سيتينجس_اتحاد_ينتريبوينت": "databind.core.settings.Union.entrypoint",
    "داتابيند_كور_سيتينجس_الياس": "databind.core.settings.Alias",
    "داتابيند_كور_سيتينجس_بريسيسيون": "databind.core.settings.Precision",
    "داتابيند_كور_سيتينجس_بريسيسيون_إلى_ديسيمال_كونتيكست": "databind.core.settings.Precision.to_decimal_context",
    "داتابيند_كور_سيتينجس_بريوريتي": "databind.core.settings.Priority",
    "داتابيند_كور_سيتينجس_بولين_سيتينج": "databind.core.settings.BooleanSetting",
    "داتابيند_كور_سيتينجس_تاريخ_فورمات": "databind.core.settings.DateFormat",
    "داتابيند_كور_سيتينجس_تاريخ_فورمات_بارس": "databind.core.settings.DateFormat.parse",
    "داتابيند_كور_سيتينجس_تاريخ_فورمات_فورمات": "databind.core.settings.DateFormat.format",
    "داتابيند_كور_سيتينجس_جلب_انوتاتيون_سيتينج": "databind.core.settings.get_annotation_setting",
    "داتابيند_كور_سيتينجس_جلب_كلاس_سيتينج": "databind.core.settings.get_class_setting",
    "داتابيند_كور_سيتينجس_جلب_كلاس_سيتينجس": "databind.core.settings.get_class_settings",
    "داتابيند_كور_سيتينجس_جلب_هيغيست_سيتينج": "databind.core.settings.get_highest_setting",
    "داتابيند_كور_سيتينجس_ديسيرياليز_اس": "databind.core.settings.DeserializeAs",
    "داتابيند_كور_سيتينجس_ريكويريد": "databind.core.settings.Required",
    "داتابيند_كور_سيتينجس_ريميندير": "databind.core.settings.Remainder",
    "داتابيند_كور_سيتينجس_سيتينج": "databind.core.settings.Setting",
    "داتابيند_كور_سيتينجس_سيتينجس": "databind.core.settings.Settings",
    "داتابيند_كور_سيتينجس_سيتينجس_أضف_بروفيدير": "databind.core.settings.Settings.add_provider",
    "داتابيند_كور_سيتينجس_سيتينجس_أضف_جلوبال": "databind.core.settings.Settings.add_global",
    "داتابيند_كور_سيتينجس_سيتينجس_أضف_كونديتيونال": "databind.core.settings.Settings.add_conditional",
    "داتابيند_كور_سيتينجس_سيتينجس_أضف_لوكال": "databind.core.settings.Settings.add_local",
    "داتابيند_كور_سيتينجس_سيتينجس_انسخ": "databind.core.settings.Settings.copy",
    "داتابيند_كور_سيتينجس_سيتينجس_بروفيدير": "databind.core.settings.SettingsProvider",
    "داتابيند_كور_سيتينجس_سيتينجس_بروفيدير_جلب_سيتينج": "databind.core.settings.SettingsProvider.get_setting",
    "داتابيند_كور_سيتينجس_سيتينجس_جلب_سيتينج": "databind.core.settings.Settings.get_setting",
    "داتابيند_كور_سيتينجس_سيرياليز_ديفاولتس": "databind.core.settings.SerializeDefaults",
    "داتابيند_كور_سيتينجس_صارم": "databind.core.settings.Strict",
    "داتابيند_كور_سيتينجس_فلاتينيد": "databind.core.settings.Flattened",
    "داتابيند_كور_سيتينجس_كلاس_مزخرف_سيتينج": "databind.core.settings.ClassDecoratorSetting",
    "داتابيند_كور_سيتينجس_يكسترا_مفاتيح": "databind.core.settings.ExtraKeys",
    "داتابيند_كور_سيتينجس_يكسترا_مفاتيح_ينفورم": "databind.core.settings.ExtraKeys.inform",
    "داتابيند_كور_كونتيكست_ديريكتيون": "databind.core.context.Direction",
    "داتابيند_كور_كونتيكست_ديريكتيون_هل_ديسيرياليز": "databind.core.context.Direction.is_deserialize",
    "داتابيند_كور_كونتيكست_ديريكتيون_هل_سيرياليز": "databind.core.context.Direction.is_serialize",
    "داتابيند_كور_كونتيكست_روت": "databind.core.context.Root",
    "داتابيند_كور_كونتيكست_فورمات_كونتيكست_تراك": "databind.core.context.format_context_trace",
    "داتابيند_كور_كونتيكست_كونتيكست": "databind.core.context.Context",
    "داتابيند_كور_كونتيكست_كونتيكست_تكرار_هيرارتشي_وب": "databind.core.context.Context.iter_hierarchy_up",
    "داتابيند_كور_كونتيكست_كونتيكست_جلب_سيتينج": "databind.core.context.Context.get_setting",
    "داتابيند_كور_كونتيكست_كونتيكست_سباون": "databind.core.context.Context.spawn",
    "داتابيند_كور_كونتيكست_كونتيكست_كونفيرت": "databind.core.context.Context.convert",
    "داتابيند_كور_كونتيكست_لوكاتيون": "databind.core.context.Location",
    "داتابيند_كور_كونفيرتير_ديليجات_إلى_كلاسميثود_كونفيرتير": "databind.core.converter.DelegateToClassmethodConverter",
    "داتابيند_كور_كونفيرتير_ديليجات_إلى_كلاسميثود_كونفيرتير_ديسيرياليز": "databind.core.converter.DelegateToClassmethodConverter.deserialize",
    "داتابيند_كور_كونفيرتير_ديليجات_إلى_كلاسميثود_كونفيرتير_سيرياليز": "databind.core.converter.DelegateToClassmethodConverter.serialize",
    "داتابيند_كور_كونفيرتير_كونفيرتير": "databind.core.converter.Converter",
    "داتابيند_كور_كونفيرتير_كونفيرتير_ديسيرياليز": "databind.core.converter.Converter.deserialize",
    "داتابيند_كور_كونفيرتير_كونفيرتير_سيرياليز": "databind.core.converter.Converter.serialize",
    "داتابيند_كور_كونفيرتير_كونفيرتير_كونفيرت": "databind.core.converter.Converter.convert",
    "داتابيند_كور_كونفيرتير_كونفيرسيون_خطأ": "databind.core.converter.ConversionError",
    "داتابيند_كور_كونفيرتير_كونفيرسيون_خطأ_يكسبيكتيد": "databind.core.converter.ConversionError.expected",
    "داتابيند_كور_كونفيرتير_مودول": "databind.core.converter.Module",
    "داتابيند_كور_كونفيرتير_مودول_جلب_كونفيرتيرس": "databind.core.converter.Module.get_converters",
    "داتابيند_كور_كونفيرتير_مودول_ريجيستير": "databind.core.converter.Module.register",
    "داتابيند_كور_كونفيرتير_مودول_كونفيرت": "databind.core.converter.Module.convert",
    "داتابيند_كور_كونفيرتير_نو_ماتشينج_كونفيرتير": "databind.core.converter.NoMatchingConverter",
    "داتابيند_كور_مابير_وبجيكت_مابير": "databind.core.mapper.ObjectMapper",
    "داتابيند_كور_مابير_وبجيكت_مابير_انسخ": "databind.core.mapper.ObjectMapper.copy",
    "داتابيند_كور_مابير_وبجيكت_مابير_ديسيرياليز": "databind.core.mapper.ObjectMapper.deserialize",
    "داتابيند_كور_مابير_وبجيكت_مابير_سيرياليز": "databind.core.mapper.ObjectMapper.serialize",
    "داتابيند_كور_مابير_وبجيكت_مابير_كونفيرت": "databind.core.mapper.ObjectMapper.convert",
    "داتابيند_كور_وتيلس_استثناء_ساف_نص": "databind.core.utils.exception_safe_str",
    "داتابيند_كور_وتيلس_تشيك_سوبكلاس_من": "databind.core.utils.check_subclass_of",
    "داتابيند_كور_وتيلس_تشيك_نوت_لاشيء": "databind.core.utils.check_not_none",
    "داتابيند_كور_وتيلس_تشيك_ينستانك_من": "databind.core.utils.check_instance_of",
    "داتابيند_كور_وتيلس_نوت_ضبط": "databind.core.utils.NotSet",
}

DATABIND_CONSTS = {
    "داتابيند_كور_داتاكلاسيس_انوتاتيونس_ميتاداتا_KEY": "databind.core.dataclasses.ANNOTATIONS_METADATA_KEY",
    "داتابيند_كور_سيتينجس_اتحاد_BEST_MATCH": "databind.core.settings.Union.BEST_MATCH",
    "داتابيند_كور_سيتينجس_اتحاد_FLAT": "databind.core.settings.Union.FLAT",
    "داتابيند_كور_سيتينجس_اتحاد_KEYED": "databind.core.settings.Union.KEYED",
    "داتابيند_كور_سيتينجس_اتحاد_نيستيد": "databind.core.settings.Union.NESTED",
    "داتابيند_كور_سيتينجس_بريوريتي_HIGH": "databind.core.settings.Priority.HIGH",
    "داتابيند_كور_سيتينجس_بريوريتي_LOW": "databind.core.settings.Priority.LOW",
    "داتابيند_كور_سيتينجس_بريوريتي_نورمال": "databind.core.settings.Priority.NORMAL",
    "داتابيند_كور_سيتينجس_بريوريتي_ولتيمات": "databind.core.settings.Priority.ULTIMATE",
}

IMPORT_MODULES = ['databind', 'databind.core.context', 'databind.core.converter', 'databind.core.dataclasses', 'databind.core.mapper', 'databind.core.schema', 'databind.core.settings', 'databind.core.union', 'databind.core.utils', 'databind.json', 'databind.json.converters', 'databind.json.module', 'databind.json.settings']
IMPORT_CHECK = r"(?<![\w.])(?:databind)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DATABIND_HELP = [
    "# databind - مكتبة databind للغة APL",
]

_DATABIND_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _databind_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DATABIND_CONSTS:
        return DATABIND_CONSTS[word]
    if word in DATABIND_FUNCS:
        return DATABIND_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DATABIND_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DATABIND_TOKEN.sub(_databind_replace, text)
