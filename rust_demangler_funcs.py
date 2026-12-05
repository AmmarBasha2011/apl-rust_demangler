"""مولّد تلقائياً — مكتبة rust_demangler لـ APL.

مكتبة rust_demangler للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rust_demangler، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RUST_DEMANGLER_FUNCS = {
    "روست_ديمانجلير_روست_روست_ديمانجلير": "rust_demangler.rust.RustDemangler",
    "روست_ديمانجلير_روست_روست_ديمانجلير_ديتيرمين_نوع": "rust_demangler.rust.RustDemangler.determine_type",
    "روست_ديمانجلير_روست_روست_ديمانجلير_ديمانجل": "rust_demangler.rust.RustDemangler.demangle",
    "روست_ديمانجلير_روست_ف_0_V_0_ديمانجلير": "rust_demangler.rust_v0.V0Demangler",
    "روست_ديمانجلير_روست_ف_0_V_0_ديمانجلير_ديمانجل": "rust_demangler.rust_v0.V0Demangler.demangle",
    "روست_ديمانجلير_روست_ف_0_V_0_ديمانجلير_سانيتي_تشيك": "rust_demangler.rust_v0.V0Demangler.sanity_check",
    "روست_ديمانجلير_روست_ف_0_بارسير": "rust_demangler.rust_v0.Parser",
    "روست_ديمانجلير_روست_ف_0_بارسير_اطّلع": "rust_demangler.rust_v0.Parser.peek",
    "روست_ديمانجلير_روست_ف_0_بارسير_التالي_فونك": "rust_demangler.rust_v0.Parser.next_func",
    "روست_ديمانجلير_روست_ف_0_بارسير_باكريف": "rust_demangler.rust_v0.Parser.backref",
    "روست_ديمانجلير_روست_ف_0_بارسير_ديجيت_10": "rust_demangler.rust_v0.Parser.digit_10",
    "روست_ديمانجلير_روست_ف_0_بارسير_ديجيت_62": "rust_demangler.rust_v0.Parser.digit_62",
    "روست_ديمانجلير_روست_ف_0_بارسير_ديسامبيجواتور": "rust_demangler.rust_v0.Parser.disambiguator",
    "روست_ديمانجلير_روست_ف_0_بارسير_سكيب_جينيريك_ارج": "rust_demangler.rust_v0.Parser.skip_generic_arg",
    "روست_ديمانجلير_روست_ف_0_بارسير_سكيب_كونست": "rust_demangler.rust_v0.Parser.skip_const",
    "روست_ديمانجلير_روست_ف_0_بارسير_سكيب_مسار": "rust_demangler.rust_v0.Parser.skip_path",
    "روست_ديمانجلير_روست_ف_0_بارسير_سكيب_نوع": "rust_demangler.rust_v0.Parser.skip_type",
    "روست_ديمانجلير_روست_ف_0_بارسير_ناميسباك": "rust_demangler.rust_v0.Parser.namespace",
    "روست_ديمانجلير_روست_ف_0_بارسير_هيكس_نيبليس": "rust_demangler.rust_v0.Parser.hex_nibbles",
    "روست_ديمانجلير_روست_ف_0_بارسير_وبت_ينتيجير_62": "rust_demangler.rust_v0.Parser.opt_integer_62",
    "روست_ديمانجلير_روست_ف_0_بارسير_يت": "rust_demangler.rust_v0.Parser.eat",
    "روست_ديمانجلير_روست_ف_0_بارسير_يدينت": "rust_demangler.rust_v0.Parser.ident",
    "روست_ديمانجلير_روست_ف_0_بارسير_ينتيجير_62": "rust_demangler.rust_v0.Parser.integer_62",
    "روست_ديمانجلير_روست_ف_0_باسيك_نوع": "rust_demangler.rust_v0.basic_type",
    "روست_ديمانجلير_روست_ف_0_برينتير": "rust_demangler.rust_v0.Printer",
    "روست_ديمانجلير_روست_ف_0_برينتير_بارسير_ماكرو": "rust_demangler.rust_v0.Printer.parser_macro",
    "روست_ديمانجلير_روست_ف_0_برينتير_بارسير_موت": "rust_demangler.rust_v0.Printer.parser_mut",
    "روست_ديمانجلير_روست_ف_0_برينتير_باكريف_برينتير": "rust_demangler.rust_v0.Printer.backref_printer",
    "روست_ديمانجلير_روست_ف_0_برينتير_برينت_جينيريك_ارج": "rust_demangler.rust_v0.Printer.print_generic_arg",
    "روست_ديمانجلير_روست_ف_0_برينتير_برينت_دين_تريت": "rust_demangler.rust_v0.Printer.print_dyn_trait",
    "روست_ديمانجلير_روست_ف_0_برينتير_برينت_سيب_قائمة": "rust_demangler.rust_v0.Printer.print_sep_list",
    "روست_ديمانجلير_روست_ف_0_برينتير_برينت_كونست": "rust_demangler.rust_v0.Printer.print_const",
    "روست_ديمانجلير_روست_ف_0_برينتير_برينت_كونست_حرف": "rust_demangler.rust_v0.Printer.print_const_char",
    "روست_ديمانجلير_روست_ف_0_برينتير_برينت_كونست_صحيح": "rust_demangler.rust_v0.Printer.print_const_int",
    "روست_ديمانجلير_روست_ف_0_برينتير_برينت_كونست_منطقي": "rust_demangler.rust_v0.Printer.print_const_bool",
    "روست_ديمانجلير_روست_ف_0_برينتير_برينت_كونست_وينت": "rust_demangler.rust_v0.Printer.print_const_uint",
    "روست_ديمانجلير_روست_ف_0_برينتير_برينت_ليفيتيم_فروم_فهرس": "rust_demangler.rust_v0.Printer.print_lifetime_from_index",
    "روست_ديمانجلير_روست_ف_0_برينتير_برينت_مسار": "rust_demangler.rust_v0.Printer.print_path",
    "روست_ديمانجلير_روست_ف_0_برينتير_برينت_مسار_ميب_افتح_جينيريكس": "rust_demangler.rust_v0.Printer.print_path_maybe_open_generics",
    "روست_ديمانجلير_روست_ف_0_برينتير_برينت_نوع": "rust_demangler.rust_v0.Printer.print_type",
    "روست_ديمانجلير_روست_ف_0_برينتير_يت": "rust_demangler.rust_v0.Printer.eat",
    "روست_ديمانجلير_روست_ف_0_برينتير_ين_بيندير": "rust_demangler.rust_v0.Printer.in_binder",
    "روست_ديمانجلير_روست_ف_0_برينتير_ينفاليد": "rust_demangler.rust_v0.Printer.invalid",
    "روست_ديمانجلير_روست_ف_0_ونابل_توف_0_ديمانجل": "rust_demangler.rust_v0.UnableTov0Demangle",
    "روست_ديمانجلير_روست_ف_0_يدينت": "rust_demangler.rust_v0.Ident",
    "روست_ديمانجلير_روست_ف_0_يدينت_أدرج": "rust_demangler.rust_v0.Ident.insert",
    "روست_ديمانجلير_روست_ف_0_يدينت_بونيكود_ديكود": "rust_demangler.rust_v0.Ident.punycode_decode",
    "روست_ديمانجلير_روست_ف_0_يدينت_تري_سمال_بونيكود_ديكود": "rust_demangler.rust_v0.Ident.try_small_punycode_decode",
    "روست_ديمانجلير_روست_ف_0_يدينت_ديسبلي": "rust_demangler.rust_v0.Ident.display",
    "روست_ديمانجلير_روست_ليجاسي_ليجاسي_ديمانجلير": "rust_demangler.rust_legacy.LegacyDemangler",
    "روست_ديمانجلير_روست_ليجاسي_ليجاسي_ديمانجلير_ديمانجل": "rust_demangler.rust_legacy.LegacyDemangler.demangle",
    "روست_ديمانجلير_روست_ليجاسي_ليجاسي_ديمانجلير_سانيتي_تشيك": "rust_demangler.rust_legacy.LegacyDemangler.sanity_check",
    "روست_ديمانجلير_روست_ليجاسي_ليجاسي_ديمانجلير_هل_اسي_بونكتواتيون": "rust_demangler.rust_legacy.LegacyDemangler.is_ascii_punctuation",
    "روست_ديمانجلير_روست_ليجاسي_ليجاسي_ديمانجلير_هل_روست_هاش": "rust_demangler.rust_legacy.LegacyDemangler.is_rust_hash",
    "روست_ديمانجلير_روست_ليجاسي_ليجاسي_ديمانجلير_هل_سيمبول_ليك": "rust_demangler.rust_legacy.LegacyDemangler.is_symbol_like",
    "روست_ديمانجلير_روست_ليجاسي_ونابل_إلى_ليجاسي_ديمانجل": "rust_demangler.rust_legacy.UnableToLegacyDemangle",
    "روست_ديمانجلير_روست_نوع_نوت_فاوند_خطأ": "rust_demangler.rust.TypeNotFoundError",
    "روست_ديمانجلير_مين_ديمانجل": "rust_demangler.main.demangle",
}

RUST_DEMANGLER_CONSTS = {
    "روست_ديمانجلير_روست_روست_ديمانجلير_ف0تيب": "rust_demangler.rust.RustDemangler.V0TYPE",
    "روست_ديمانجلير_روست_روست_ديمانجلير_ليجاسيتيب": "rust_demangler.rust.RustDemangler.LEGACYTYPE",
}

IMPORT_MODULES = ['rust_demangler', 'rust_demangler.main', 'rust_demangler.rust', 'rust_demangler.rust_legacy', 'rust_demangler.rust_v0']
IMPORT_CHECK = r"(?<![\w.])(?:rust_demangler)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RUST_DEMANGLER_HELP = [
    "# rust_demangler - مكتبة rust_demangler للغة APL",
]

_RUST_DEMANGLER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rust_demangler_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RUST_DEMANGLER_CONSTS:
        return RUST_DEMANGLER_CONSTS[word]
    if word in RUST_DEMANGLER_FUNCS:
        return RUST_DEMANGLER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RUST_DEMANGLER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RUST_DEMANGLER_TOKEN.sub(_rust_demangler_replace, text)
