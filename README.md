# مكتبة il2cpp_strings_patcher للغة APL

مكتبة il2cpp_strings للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `il2cpp_strings`.

## التثبيت

```
عمار مكتبة تحميل il2cpp_strings_patcher
```

أو من داخل مشروعك:

```apl
استورد il2cpp_strings
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `il2cpp_strings`، فلازم تكون متسطبة:

```
pip install il2cpp-strings-patcher
```

## الكلمات اللي بتضيفها

**16 عنصراً عربياً** (الدوال: 8، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يل_2_كب_سترينجس_باتشير_سترينجس_باتشير` | `il2cpp_strings.patcher.StringsPatcher` | دالة |
| `يل_2_كب_سترينجس_باتشير_سترينجس_باتشير_باتش_ليتيرالس` | `il2cpp_strings.patcher.StringsPatcher.patch_literals` | دالة |
| `يل_2_كب_سترينجس_باتشير_سترينجس_باتشير_جينيرات_باتشيد_ملف` | `il2cpp_strings.patcher.StringsPatcher.generate_patched_file` | دالة |
| `يل_2_كب_سترينجس_باتشير_نص_ليتيرال` | `il2cpp_strings.patcher.StringLiteral` | دالة |
| `يل_2_كب_سترينجس_باتشير_نص_ليتيرال_باتش` | `il2cpp_strings.patcher.StringLiteral.patch` | دالة |
| `يل_2_كب_سترينجس_باتشير_نص_ليتيرال_جلب_باتشيد_بايتات` | `il2cpp_strings.patcher.StringLiteral.get_patched_bytes` | دالة |
| `يل_2_كب_سترينجس_باتشير_نص_ليتيرال_جلب_باتشيد_نص` | `il2cpp_strings.patcher.StringLiteral.get_patched_string` | دالة |
| `يل_2_كب_سترينجس_باتشير_نص_ليتيرال_هل_باتشيد` | `il2cpp_strings.patcher.StringLiteral.is_patched` | دالة |
| `يل_2_كب_سترينجس_باتشير_SEEK_END` | `il2cpp_strings.patcher.SEEK_END` | ثابت |
| `يل_2_كب_سترينجس_باتشير_SIZE_لوكوب_TABLE_ITEM` | `il2cpp_strings.patcher.SIZE_LOOKUP_TABLE_ITEM` | ثابت |
| `يل_2_كب_سترينجس_باتشير_SIZE_نص_DATA_اليجنمينت` | `il2cpp_strings.patcher.SIZE_STRING_DATA_ALIGNMENT` | ثابت |
| `يل_2_كب_سترينجس_باتشير_ميتاداتا_MAGIC_BYTES` | `il2cpp_strings.patcher.METADATA_MAGIC_BYTES` | ثابت |
| `يل_2_كب_سترينجس_باتشير_وفسيت_لوكوب_TABLE_SIZE` | `il2cpp_strings.patcher.OFFSET_LOOKUP_TABLE_SIZE` | ثابت |
| `يل_2_كب_سترينجس_باتشير_وفسيت_لوكوب_TABLE_وفسيت` | `il2cpp_strings.patcher.OFFSET_LOOKUP_TABLE_OFFSET` | ثابت |
| `يل_2_كب_سترينجس_باتشير_وفسيت_نص_ليتيرال_DATA_SIZE` | `il2cpp_strings.patcher.OFFSET_STRING_LITERAL_DATA_SIZE` | ثابت |
| `يل_2_كب_سترينجس_باتشير_وفسيت_نص_ليتيرال_DATA_وفسيت` | `il2cpp_strings.patcher.OFFSET_STRING_LITERAL_DATA_OFFSET` | ثابت |
