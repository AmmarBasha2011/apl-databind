Last updated: 2026-12-06

# مكتبة databind للغة APL

مكتبة databind للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `databind`.

## التثبيت

```
عمار مكتبة تحميل databind
```

أو من داخل مشروعك:

```apl
استورد databind
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `databind`، فلازم تكون متسطبة:

```
pip install databind
```

## الكلمات اللي بتضيفها

**152 عنصراً عربياً** (الدوال: 143، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `داتابيند_جسون_جلب_وبجيكت_مابير` | `databind.json.get_object_mapper` | دالة |
| `داتابيند_جسون_حمّل` | `databind.json.load` | دالة |
| `داتابيند_جسون_دومبس` | `databind.json.dumps` | دالة |
| `داتابيند_جسون_سيتينجس_جسون_كونفيرتير` | `databind.json.settings.JsonConverter` | دالة |
| `داتابيند_جسون_سيتينجس_جسون_كونفيرتير_وسينج_كلاسميثودس` | `databind.json.settings.JsonConverter.using_classmethods` | دالة |
| `داتابيند_جسون_سيتينجس_كونفيرتير_سوبلير` | `databind.json.settings.ConverterSupplier` | دالة |
| `داتابيند_جسون_فرّغ` | `databind.json.dump` | دالة |
| `داتابيند_جسون_كونفيرتيرس_أي_كونفيرتير` | `databind.json.converters.AnyConverter` | دالة |
| `داتابيند_جسون_كونفيرتيرس_أي_كونفيرتير_كونفيرت` | `databind.json.converters.AnyConverter.convert` | دالة |
| `داتابيند_جسون_كونفيرتيرس_اتحاد_كونفيرتير` | `databind.json.converters.UnionConverter` | دالة |
| `داتابيند_جسون_كونفيرتيرس_اتحاد_كونفيرتير_كونفيرت` | `databind.json.converters.UnionConverter.convert` | دالة |
| `داتابيند_جسون_كونفيرتيرس_بلين_داتاتيب_كونفيرتير` | `databind.json.converters.PlainDatatypeConverter` | دالة |
| `داتابيند_جسون_كونفيرتيرس_بلين_داتاتيب_كونفيرتير_كونفيرت` | `databind.json.converters.PlainDatatypeConverter.convert` | دالة |
| `داتابيند_جسون_كونفيرتيرس_تاريخ_ووقت_كونفيرتير` | `databind.json.converters.DatetimeConverter` | دالة |
| `داتابيند_جسون_كونفيرتيرس_تاريخ_ووقت_كونفيرتير_كونفيرت` | `databind.json.converters.DatetimeConverter.convert` | دالة |
| `داتابيند_جسون_كونفيرتيرس_ديسيمال_كونفيرتير` | `databind.json.converters.DecimalConverter` | دالة |
| `داتابيند_جسون_كونفيرتيرس_ديسيمال_كونفيرتير_كونفيرت` | `databind.json.converters.DecimalConverter.convert` | دالة |
| `داتابيند_جسون_كونفيرتيرس_سترينجيفي_كونفيرتير` | `databind.json.converters.StringifyConverter` | دالة |
| `داتابيند_جسون_كونفيرتيرس_سترينجيفي_كونفيرتير_كونفيرت` | `databind.json.converters.StringifyConverter.convert` | دالة |
| `داتابيند_جسون_كونفيرتيرس_ستشيما_كونفيرتير` | `databind.json.converters.SchemaConverter` | دالة |
| `داتابيند_جسون_كونفيرتيرس_ستشيما_كونفيرتير_ديسيرياليز` | `databind.json.converters.SchemaConverter.deserialize` | دالة |
| `داتابيند_جسون_كونفيرتيرس_ستشيما_كونفيرتير_ديسيرياليز_فروم_ستشيما` | `databind.json.converters.SchemaConverter.deserialize_from_schema` | دالة |
| `داتابيند_جسون_كونفيرتيرس_ستشيما_كونفيرتير_سيرياليز` | `databind.json.converters.SchemaConverter.serialize` | دالة |
| `داتابيند_جسون_كونفيرتيرس_ستشيما_كونفيرتير_سيرياليز_فروم_ستشيما` | `databind.json.converters.SchemaConverter.serialize_from_schema` | دالة |
| `داتابيند_جسون_كونفيرتيرس_كوليكتيون_كونفيرتير` | `databind.json.converters.CollectionConverter` | دالة |
| `داتابيند_جسون_كونفيرتيرس_كوليكتيون_كونفيرتير_كونفيرت` | `databind.json.converters.CollectionConverter.convert` | دالة |
| `داتابيند_جسون_كونفيرتيرس_ليتيرال_كونفيرتير` | `databind.json.converters.LiteralConverter` | دالة |
| `داتابيند_جسون_كونفيرتيرس_ليتيرال_كونفيرتير_كونفيرت` | `databind.json.converters.LiteralConverter.convert` | دالة |
| `داتابيند_جسون_كونفيرتيرس_مابينج_كونفيرتير` | `databind.json.converters.MappingConverter` | دالة |
| `داتابيند_جسون_كونفيرتيرس_مابينج_كونفيرتير_كونفيرت` | `databind.json.converters.MappingConverter.convert` | دالة |
| `داتابيند_جسون_كونفيرتيرس_وبتيونال_كونفيرتير` | `databind.json.converters.OptionalConverter` | دالة |
| `داتابيند_جسون_كونفيرتيرس_وبتيونال_كونفيرتير_كونفيرت` | `databind.json.converters.OptionalConverter.convert` | دالة |
| `داتابيند_جسون_كونفيرتيرس_ينوم_كونفيرتير` | `databind.json.converters.EnumConverter` | دالة |
| `داتابيند_جسون_كونفيرتيرس_ينوم_كونفيرتير_كونفيرت` | `databind.json.converters.EnumConverter.convert` | دالة |
| `داتابيند_جسون_لودس` | `databind.json.loads` | دالة |
| `داتابيند_جسون_مودول_جسون_كونفيرتير_سوبورت` | `databind.json.module.JsonConverterSupport` | دالة |
| `داتابيند_جسون_مودول_جسون_كونفيرتير_سوبورت_جلب_كونفيرتيرس` | `databind.json.module.JsonConverterSupport.get_converters` | دالة |
| `داتابيند_جسون_مودول_جسون_مودول` | `databind.json.module.JsonModule` | دالة |
| `داتابيند_كور_اتحاد_اتحاد_ميمبيرس` | `databind.core.union.UnionMembers` | دالة |
| `داتابيند_كور_اتحاد_اتحاد_ميمبيرس_جلب_نوع_حسب_يد` | `databind.core.union.UnionMembers.get_type_by_id` | دالة |
| `داتابيند_كور_اتحاد_اتحاد_ميمبيرس_جلب_نوع_يد` | `databind.core.union.UnionMembers.get_type_id` | دالة |
| `داتابيند_كور_اتحاد_اتحاد_ميمبيرس_جلب_نوع_يد_فور_قيمة` | `databind.core.union.UnionMembers.get_type_id_for_value` | دالة |
| `داتابيند_كور_اتحاد_اتحاد_ميمبيرس_جلب_نوع_يدس` | `databind.core.union.UnionMembers.get_type_ids` | دالة |
| `داتابيند_كور_اتحاد_تكرار_ينتري_بوينتس` | `databind.core.union.iter_entry_points` | دالة |
| `داتابيند_كور_اتحاد_ستاتيك_اتحاد_ميمبيرس` | `databind.core.union.StaticUnionMembers` | دالة |
| `داتابيند_كور_اتحاد_ستاتيك_اتحاد_ميمبيرس_جلب_نوع_حسب_يد` | `databind.core.union.StaticUnionMembers.get_type_by_id` | دالة |
| `داتابيند_كور_اتحاد_ستاتيك_اتحاد_ميمبيرس_جلب_نوع_يد` | `databind.core.union.StaticUnionMembers.get_type_id` | دالة |
| `داتابيند_كور_اتحاد_ستاتيك_اتحاد_ميمبيرس_جلب_نوع_يد_فور_قيمة` | `databind.core.union.StaticUnionMembers.get_type_id_for_value` | دالة |
| `داتابيند_كور_اتحاد_ستاتيك_اتحاد_ميمبيرس_جلب_نوع_يدس` | `databind.core.union.StaticUnionMembers.get_type_ids` | دالة |
| `داتابيند_كور_اتحاد_ستاتيك_اتحاد_ميمبيرس_ريجيستير` | `databind.core.union.StaticUnionMembers.register` | دالة |
| `داتابيند_كور_اتحاد_سلسلة_اتحاد_ميمبيرس` | `databind.core.union.ChainUnionMembers` | دالة |
| `داتابيند_كور_اتحاد_سلسلة_اتحاد_ميمبيرس_جلب_نوع_حسب_يد` | `databind.core.union.ChainUnionMembers.get_type_by_id` | دالة |
| `داتابيند_كور_اتحاد_سلسلة_اتحاد_ميمبيرس_جلب_نوع_يد` | `databind.core.union.ChainUnionMembers.get_type_id` | دالة |
| `داتابيند_كور_اتحاد_سلسلة_اتحاد_ميمبيرس_جلب_نوع_يد_فور_قيمة` | `databind.core.union.ChainUnionMembers.get_type_id_for_value` | دالة |
| `داتابيند_كور_اتحاد_سلسلة_اتحاد_ميمبيرس_جلب_نوع_يدس` | `databind.core.union.ChainUnionMembers.get_type_ids` | دالة |
| `داتابيند_كور_اتحاد_يمبورت_اتحاد_ميمبيرس` | `databind.core.union.ImportUnionMembers` | دالة |
| `داتابيند_كور_اتحاد_يمبورت_اتحاد_ميمبيرس_جلب_نوع_حسب_يد` | `databind.core.union.ImportUnionMembers.get_type_by_id` | دالة |
| `داتابيند_كور_اتحاد_يمبورت_اتحاد_ميمبيرس_جلب_نوع_يد` | `databind.core.union.ImportUnionMembers.get_type_id` | دالة |
| `داتابيند_كور_اتحاد_يمبورت_اتحاد_ميمبيرس_جلب_نوع_يدس` | `databind.core.union.ImportUnionMembers.get_type_ids` | دالة |
| `داتابيند_كور_اتحاد_ينتريبوينت_اتحاد_ميمبيرس` | `databind.core.union.EntrypointUnionMembers` | دالة |
| `داتابيند_كور_اتحاد_ينتريبوينت_اتحاد_ميمبيرس_جلب_نوع_حسب_يد` | `databind.core.union.EntrypointUnionMembers.get_type_by_id` | دالة |
| `داتابيند_كور_اتحاد_ينتريبوينت_اتحاد_ميمبيرس_جلب_نوع_يد` | `databind.core.union.EntrypointUnionMembers.get_type_id` | دالة |
| `داتابيند_كور_اتحاد_ينتريبوينت_اتحاد_ميمبيرس_جلب_نوع_يدس` | `databind.core.union.EntrypointUnionMembers.get_type_ids` | دالة |
| `داتابيند_كور_داتاكلاسيس_داتاكلاس` | `databind.core.dataclasses.dataclass` | دالة |
| `داتابيند_كور_داتاكلاسيس_فيلد` | `databind.core.dataclasses.field` | دالة |
| `داتابيند_كور_ستشيما_جلب_فيلدس_يكسبانديد` | `databind.core.schema.get_fields_expanded` | دالة |
| `داتابيند_كور_ستشيما_ستشيما` | `databind.core.schema.Schema` | دالة |
| `داتابيند_كور_ستشيما_فيلد` | `databind.core.schema.Field` | دالة |
| `داتابيند_كور_ستشيما_فيلد_جلب_افتراضي` | `databind.core.schema.Field.get_default` | دالة |
| `داتابيند_كور_ستشيما_فيلد_يملك_افتراضي` | `databind.core.schema.Field.has_default` | دالة |
| `داتابيند_كور_ستشيما_كونفيرت_إلى_ستشيما` | `databind.core.schema.convert_to_schema` | دالة |
| `داتابيند_كور_ستشيما_كونفيرت_تيبيد_قاموس_إلى_ستشيما` | `databind.core.schema.convert_typed_dict_to_schema` | دالة |
| `داتابيند_كور_ستشيما_كونفيرت_داتاكلاس_إلى_ستشيما` | `databind.core.schema.convert_dataclass_to_schema` | دالة |
| `داتابيند_كور_سيتينجس_اتحاد` | `databind.core.settings.Union` | دالة |
| `داتابيند_كور_سيتينجس_اتحاد_ريجيستير` | `databind.core.settings.Union.register` | دالة |
| `داتابيند_كور_سيتينجس_اتحاد_يمبورت` | `databind.core.settings.Union.import_` | دالة |
| `داتابيند_كور_سيتينجس_اتحاد_ينتريبوينت` | `databind.core.settings.Union.entrypoint` | دالة |
| `داتابيند_كور_سيتينجس_الياس` | `databind.core.settings.Alias` | دالة |
| `داتابيند_كور_سيتينجس_بريسيسيون` | `databind.core.settings.Precision` | دالة |
| `داتابيند_كور_سيتينجس_بريسيسيون_إلى_ديسيمال_كونتيكست` | `databind.core.settings.Precision.to_decimal_context` | دالة |
| `داتابيند_كور_سيتينجس_بريوريتي` | `databind.core.settings.Priority` | دالة |
| `داتابيند_كور_سيتينجس_بولين_سيتينج` | `databind.core.settings.BooleanSetting` | دالة |
| `داتابيند_كور_سيتينجس_تاريخ_فورمات` | `databind.core.settings.DateFormat` | دالة |
| `داتابيند_كور_سيتينجس_تاريخ_فورمات_بارس` | `databind.core.settings.DateFormat.parse` | دالة |
| `داتابيند_كور_سيتينجس_تاريخ_فورمات_فورمات` | `databind.core.settings.DateFormat.format` | دالة |
| `داتابيند_كور_سيتينجس_جلب_انوتاتيون_سيتينج` | `databind.core.settings.get_annotation_setting` | دالة |
| `داتابيند_كور_سيتينجس_جلب_كلاس_سيتينج` | `databind.core.settings.get_class_setting` | دالة |
| `داتابيند_كور_سيتينجس_جلب_كلاس_سيتينجس` | `databind.core.settings.get_class_settings` | دالة |
| `داتابيند_كور_سيتينجس_جلب_هيغيست_سيتينج` | `databind.core.settings.get_highest_setting` | دالة |
| `داتابيند_كور_سيتينجس_ديسيرياليز_اس` | `databind.core.settings.DeserializeAs` | دالة |
| `داتابيند_كور_سيتينجس_ريكويريد` | `databind.core.settings.Required` | دالة |
| `داتابيند_كور_سيتينجس_ريميندير` | `databind.core.settings.Remainder` | دالة |
| `داتابيند_كور_سيتينجس_سيتينج` | `databind.core.settings.Setting` | دالة |
| `داتابيند_كور_سيتينجس_سيتينجس` | `databind.core.settings.Settings` | دالة |
| `داتابيند_كور_سيتينجس_سيتينجس_أضف_بروفيدير` | `databind.core.settings.Settings.add_provider` | دالة |
| `داتابيند_كور_سيتينجس_سيتينجس_أضف_جلوبال` | `databind.core.settings.Settings.add_global` | دالة |
| `داتابيند_كور_سيتينجس_سيتينجس_أضف_كونديتيونال` | `databind.core.settings.Settings.add_conditional` | دالة |
| `داتابيند_كور_سيتينجس_سيتينجس_أضف_لوكال` | `databind.core.settings.Settings.add_local` | دالة |
| `داتابيند_كور_سيتينجس_سيتينجس_انسخ` | `databind.core.settings.Settings.copy` | دالة |
| `داتابيند_كور_سيتينجس_سيتينجس_بروفيدير` | `databind.core.settings.SettingsProvider` | دالة |
| `داتابيند_كور_سيتينجس_سيتينجس_بروفيدير_جلب_سيتينج` | `databind.core.settings.SettingsProvider.get_setting` | دالة |
| `داتابيند_كور_سيتينجس_سيتينجس_جلب_سيتينج` | `databind.core.settings.Settings.get_setting` | دالة |
| `داتابيند_كور_سيتينجس_سيرياليز_ديفاولتس` | `databind.core.settings.SerializeDefaults` | دالة |
| `داتابيند_كور_سيتينجس_صارم` | `databind.core.settings.Strict` | دالة |
| `داتابيند_كور_سيتينجس_فلاتينيد` | `databind.core.settings.Flattened` | دالة |
| `داتابيند_كور_سيتينجس_كلاس_مزخرف_سيتينج` | `databind.core.settings.ClassDecoratorSetting` | دالة |
| `داتابيند_كور_سيتينجس_يكسترا_مفاتيح` | `databind.core.settings.ExtraKeys` | دالة |
| `داتابيند_كور_سيتينجس_يكسترا_مفاتيح_ينفورم` | `databind.core.settings.ExtraKeys.inform` | دالة |
| `داتابيند_كور_كونتيكست_ديريكتيون` | `databind.core.context.Direction` | دالة |
| `داتابيند_كور_كونتيكست_ديريكتيون_هل_ديسيرياليز` | `databind.core.context.Direction.is_deserialize` | دالة |
| `داتابيند_كور_كونتيكست_ديريكتيون_هل_سيرياليز` | `databind.core.context.Direction.is_serialize` | دالة |
| `داتابيند_كور_كونتيكست_روت` | `databind.core.context.Root` | دالة |
| `داتابيند_كور_كونتيكست_فورمات_كونتيكست_تراك` | `databind.core.context.format_context_trace` | دالة |
| `داتابيند_كور_كونتيكست_كونتيكست` | `databind.core.context.Context` | دالة |
| `داتابيند_كور_كونتيكست_كونتيكست_تكرار_هيرارتشي_وب` | `databind.core.context.Context.iter_hierarchy_up` | دالة |
| `داتابيند_كور_كونتيكست_كونتيكست_جلب_سيتينج` | `databind.core.context.Context.get_setting` | دالة |
| `داتابيند_كور_كونتيكست_كونتيكست_سباون` | `databind.core.context.Context.spawn` | دالة |
| `داتابيند_كور_كونتيكست_كونتيكست_كونفيرت` | `databind.core.context.Context.convert` | دالة |
| `داتابيند_كور_كونتيكست_لوكاتيون` | `databind.core.context.Location` | دالة |
| `داتابيند_كور_كونفيرتير_ديليجات_إلى_كلاسميثود_كونفيرتير` | `databind.core.converter.DelegateToClassmethodConverter` | دالة |
| `داتابيند_كور_كونفيرتير_ديليجات_إلى_كلاسميثود_كونفيرتير_ديسيرياليز` | `databind.core.converter.DelegateToClassmethodConverter.deserialize` | دالة |
| `داتابيند_كور_كونفيرتير_ديليجات_إلى_كلاسميثود_كونفيرتير_سيرياليز` | `databind.core.converter.DelegateToClassmethodConverter.serialize` | دالة |
| `داتابيند_كور_كونفيرتير_كونفيرتير` | `databind.core.converter.Converter` | دالة |
| `داتابيند_كور_كونفيرتير_كونفيرتير_ديسيرياليز` | `databind.core.converter.Converter.deserialize` | دالة |
| `داتابيند_كور_كونفيرتير_كونفيرتير_سيرياليز` | `databind.core.converter.Converter.serialize` | دالة |
| `داتابيند_كور_كونفيرتير_كونفيرتير_كونفيرت` | `databind.core.converter.Converter.convert` | دالة |
| `داتابيند_كور_كونفيرتير_كونفيرسيون_خطأ` | `databind.core.converter.ConversionError` | دالة |
| `داتابيند_كور_كونفيرتير_كونفيرسيون_خطأ_يكسبيكتيد` | `databind.core.converter.ConversionError.expected` | دالة |
| `داتابيند_كور_كونفيرتير_مودول` | `databind.core.converter.Module` | دالة |
| `داتابيند_كور_كونفيرتير_مودول_جلب_كونفيرتيرس` | `databind.core.converter.Module.get_converters` | دالة |
| `داتابيند_كور_كونفيرتير_مودول_ريجيستير` | `databind.core.converter.Module.register` | دالة |
| `داتابيند_كور_كونفيرتير_مودول_كونفيرت` | `databind.core.converter.Module.convert` | دالة |
| `داتابيند_كور_كونفيرتير_نو_ماتشينج_كونفيرتير` | `databind.core.converter.NoMatchingConverter` | دالة |
| `داتابيند_كور_مابير_وبجيكت_مابير` | `databind.core.mapper.ObjectMapper` | دالة |
| `داتابيند_كور_مابير_وبجيكت_مابير_انسخ` | `databind.core.mapper.ObjectMapper.copy` | دالة |
| `داتابيند_كور_مابير_وبجيكت_مابير_ديسيرياليز` | `databind.core.mapper.ObjectMapper.deserialize` | دالة |
| `داتابيند_كور_مابير_وبجيكت_مابير_سيرياليز` | `databind.core.mapper.ObjectMapper.serialize` | دالة |
| `داتابيند_كور_مابير_وبجيكت_مابير_كونفيرت` | `databind.core.mapper.ObjectMapper.convert` | دالة |
| `داتابيند_كور_وتيلس_استثناء_ساف_نص` | `databind.core.utils.exception_safe_str` | دالة |
| `داتابيند_كور_وتيلس_تشيك_سوبكلاس_من` | `databind.core.utils.check_subclass_of` | دالة |
| `داتابيند_كور_وتيلس_تشيك_نوت_لاشيء` | `databind.core.utils.check_not_none` | دالة |
| `داتابيند_كور_وتيلس_تشيك_ينستانك_من` | `databind.core.utils.check_instance_of` | دالة |
| `داتابيند_كور_وتيلس_نوت_ضبط` | `databind.core.utils.NotSet` | دالة |
| `داتابيند_كور_داتاكلاسيس_انوتاتيونس_ميتاداتا_KEY` | `databind.core.dataclasses.ANNOTATIONS_METADATA_KEY` | ثابت |
| `داتابيند_كور_سيتينجس_اتحاد_BEST_MATCH` | `databind.core.settings.Union.BEST_MATCH` | ثابت |
| `داتابيند_كور_سيتينجس_اتحاد_FLAT` | `databind.core.settings.Union.FLAT` | ثابت |
| `داتابيند_كور_سيتينجس_اتحاد_KEYED` | `databind.core.settings.Union.KEYED` | ثابت |
| `داتابيند_كور_سيتينجس_اتحاد_نيستيد` | `databind.core.settings.Union.NESTED` | ثابت |
| `داتابيند_كور_سيتينجس_بريوريتي_HIGH` | `databind.core.settings.Priority.HIGH` | ثابت |
| `داتابيند_كور_سيتينجس_بريوريتي_LOW` | `databind.core.settings.Priority.LOW` | ثابت |
| `داتابيند_كور_سيتينجس_بريوريتي_نورمال` | `databind.core.settings.Priority.NORMAL` | ثابت |
| `داتابيند_كور_سيتينجس_بريوريتي_ولتيمات` | `databind.core.settings.Priority.ULTIMATE` | ثابت |
