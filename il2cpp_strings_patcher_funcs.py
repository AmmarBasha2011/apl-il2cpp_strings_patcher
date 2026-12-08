"""مولّد تلقائياً — مكتبة il2cpp_strings_patcher لـ APL.

مكتبة il2cpp_strings للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية il2cpp_strings، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IL2CPP_STRINGS_PATCHER_FUNCS = {
    "يل_2_كب_سترينجس_باتشير_سترينجس_باتشير": "il2cpp_strings.patcher.StringsPatcher",
    "يل_2_كب_سترينجس_باتشير_سترينجس_باتشير_باتش_ليتيرالس": "il2cpp_strings.patcher.StringsPatcher.patch_literals",
    "يل_2_كب_سترينجس_باتشير_سترينجس_باتشير_جينيرات_باتشيد_ملف": "il2cpp_strings.patcher.StringsPatcher.generate_patched_file",
    "يل_2_كب_سترينجس_باتشير_نص_ليتيرال": "il2cpp_strings.patcher.StringLiteral",
    "يل_2_كب_سترينجس_باتشير_نص_ليتيرال_باتش": "il2cpp_strings.patcher.StringLiteral.patch",
    "يل_2_كب_سترينجس_باتشير_نص_ليتيرال_جلب_باتشيد_بايتات": "il2cpp_strings.patcher.StringLiteral.get_patched_bytes",
    "يل_2_كب_سترينجس_باتشير_نص_ليتيرال_جلب_باتشيد_نص": "il2cpp_strings.patcher.StringLiteral.get_patched_string",
    "يل_2_كب_سترينجس_باتشير_نص_ليتيرال_هل_باتشيد": "il2cpp_strings.patcher.StringLiteral.is_patched",
}

IL2CPP_STRINGS_PATCHER_CONSTS = {
    "يل_2_كب_سترينجس_باتشير_SEEK_END": "il2cpp_strings.patcher.SEEK_END",
    "يل_2_كب_سترينجس_باتشير_SIZE_لوكوب_TABLE_ITEM": "il2cpp_strings.patcher.SIZE_LOOKUP_TABLE_ITEM",
    "يل_2_كب_سترينجس_باتشير_SIZE_نص_DATA_اليجنمينت": "il2cpp_strings.patcher.SIZE_STRING_DATA_ALIGNMENT",
    "يل_2_كب_سترينجس_باتشير_ميتاداتا_MAGIC_BYTES": "il2cpp_strings.patcher.METADATA_MAGIC_BYTES",
    "يل_2_كب_سترينجس_باتشير_وفسيت_لوكوب_TABLE_SIZE": "il2cpp_strings.patcher.OFFSET_LOOKUP_TABLE_SIZE",
    "يل_2_كب_سترينجس_باتشير_وفسيت_لوكوب_TABLE_وفسيت": "il2cpp_strings.patcher.OFFSET_LOOKUP_TABLE_OFFSET",
    "يل_2_كب_سترينجس_باتشير_وفسيت_نص_ليتيرال_DATA_SIZE": "il2cpp_strings.patcher.OFFSET_STRING_LITERAL_DATA_SIZE",
    "يل_2_كب_سترينجس_باتشير_وفسيت_نص_ليتيرال_DATA_وفسيت": "il2cpp_strings.patcher.OFFSET_STRING_LITERAL_DATA_OFFSET",
}

IMPORT_MODULES = ['il2cpp_strings', 'il2cpp_strings.patcher']
IMPORT_CHECK = r"(?<![\w.])(?:il2cpp_strings)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IL2CPP_STRINGS_PATCHER_HELP = [
    "# il2cpp_strings_patcher - مكتبة il2cpp_strings للغة APL",
]

_IL2CPP_STRINGS_PATCHER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _il2cpp_strings_patcher_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IL2CPP_STRINGS_PATCHER_CONSTS:
        return IL2CPP_STRINGS_PATCHER_CONSTS[word]
    if word in IL2CPP_STRINGS_PATCHER_FUNCS:
        return IL2CPP_STRINGS_PATCHER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IL2CPP_STRINGS_PATCHER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IL2CPP_STRINGS_PATCHER_TOKEN.sub(_il2cpp_strings_patcher_replace, text)
