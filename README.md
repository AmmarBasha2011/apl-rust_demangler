Last updated: 2026-12-05

# مكتبة rust_demangler للغة APL

مكتبة rust_demangler للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `rust_demangler`.

## التثبيت

```
عمار مكتبة تحميل rust_demangler
```

أو من داخل مشروعك:

```apl
استورد rust_demangler
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `rust_demangler`، فلازم تكون متسطبة:

```
pip install rust-demangler
```

## الكلمات اللي بتضيفها

**60 عنصراً عربياً** (الدوال: 58، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `روست_ديمانجلير_روست_روست_ديمانجلير` | `rust_demangler.rust.RustDemangler` | دالة |
| `روست_ديمانجلير_روست_روست_ديمانجلير_ديتيرمين_نوع` | `rust_demangler.rust.RustDemangler.determine_type` | دالة |
| `روست_ديمانجلير_روست_روست_ديمانجلير_ديمانجل` | `rust_demangler.rust.RustDemangler.demangle` | دالة |
| `روست_ديمانجلير_روست_ف_0_V_0_ديمانجلير` | `rust_demangler.rust_v0.V0Demangler` | دالة |
| `روست_ديمانجلير_روست_ف_0_V_0_ديمانجلير_ديمانجل` | `rust_demangler.rust_v0.V0Demangler.demangle` | دالة |
| `روست_ديمانجلير_روست_ف_0_V_0_ديمانجلير_سانيتي_تشيك` | `rust_demangler.rust_v0.V0Demangler.sanity_check` | دالة |
| `روست_ديمانجلير_روست_ف_0_بارسير` | `rust_demangler.rust_v0.Parser` | دالة |
| `روست_ديمانجلير_روست_ف_0_بارسير_اطّلع` | `rust_demangler.rust_v0.Parser.peek` | دالة |
| `روست_ديمانجلير_روست_ف_0_بارسير_التالي_فونك` | `rust_demangler.rust_v0.Parser.next_func` | دالة |
| `روست_ديمانجلير_روست_ف_0_بارسير_باكريف` | `rust_demangler.rust_v0.Parser.backref` | دالة |
| `روست_ديمانجلير_روست_ف_0_بارسير_ديجيت_10` | `rust_demangler.rust_v0.Parser.digit_10` | دالة |
| `روست_ديمانجلير_روست_ف_0_بارسير_ديجيت_62` | `rust_demangler.rust_v0.Parser.digit_62` | دالة |
| `روست_ديمانجلير_روست_ف_0_بارسير_ديسامبيجواتور` | `rust_demangler.rust_v0.Parser.disambiguator` | دالة |
| `روست_ديمانجلير_روست_ف_0_بارسير_سكيب_جينيريك_ارج` | `rust_demangler.rust_v0.Parser.skip_generic_arg` | دالة |
| `روست_ديمانجلير_روست_ف_0_بارسير_سكيب_كونست` | `rust_demangler.rust_v0.Parser.skip_const` | دالة |
| `روست_ديمانجلير_روست_ف_0_بارسير_سكيب_مسار` | `rust_demangler.rust_v0.Parser.skip_path` | دالة |
| `روست_ديمانجلير_روست_ف_0_بارسير_سكيب_نوع` | `rust_demangler.rust_v0.Parser.skip_type` | دالة |
| `روست_ديمانجلير_روست_ف_0_بارسير_ناميسباك` | `rust_demangler.rust_v0.Parser.namespace` | دالة |
| `روست_ديمانجلير_روست_ف_0_بارسير_هيكس_نيبليس` | `rust_demangler.rust_v0.Parser.hex_nibbles` | دالة |
| `روست_ديمانجلير_روست_ف_0_بارسير_وبت_ينتيجير_62` | `rust_demangler.rust_v0.Parser.opt_integer_62` | دالة |
| `روست_ديمانجلير_روست_ف_0_بارسير_يت` | `rust_demangler.rust_v0.Parser.eat` | دالة |
| `روست_ديمانجلير_روست_ف_0_بارسير_يدينت` | `rust_demangler.rust_v0.Parser.ident` | دالة |
| `روست_ديمانجلير_روست_ف_0_بارسير_ينتيجير_62` | `rust_demangler.rust_v0.Parser.integer_62` | دالة |
| `روست_ديمانجلير_روست_ف_0_باسيك_نوع` | `rust_demangler.rust_v0.basic_type` | دالة |
| `روست_ديمانجلير_روست_ف_0_برينتير` | `rust_demangler.rust_v0.Printer` | دالة |
| `روست_ديمانجلير_روست_ف_0_برينتير_بارسير_ماكرو` | `rust_demangler.rust_v0.Printer.parser_macro` | دالة |
| `روست_ديمانجلير_روست_ف_0_برينتير_بارسير_موت` | `rust_demangler.rust_v0.Printer.parser_mut` | دالة |
| `روست_ديمانجلير_روست_ف_0_برينتير_باكريف_برينتير` | `rust_demangler.rust_v0.Printer.backref_printer` | دالة |
| `روست_ديمانجلير_روست_ف_0_برينتير_برينت_جينيريك_ارج` | `rust_demangler.rust_v0.Printer.print_generic_arg` | دالة |
| `روست_ديمانجلير_روست_ف_0_برينتير_برينت_دين_تريت` | `rust_demangler.rust_v0.Printer.print_dyn_trait` | دالة |
| `روست_ديمانجلير_روست_ف_0_برينتير_برينت_سيب_قائمة` | `rust_demangler.rust_v0.Printer.print_sep_list` | دالة |
| `روست_ديمانجلير_روست_ف_0_برينتير_برينت_كونست` | `rust_demangler.rust_v0.Printer.print_const` | دالة |
| `روست_ديمانجلير_روست_ف_0_برينتير_برينت_كونست_حرف` | `rust_demangler.rust_v0.Printer.print_const_char` | دالة |
| `روست_ديمانجلير_روست_ف_0_برينتير_برينت_كونست_صحيح` | `rust_demangler.rust_v0.Printer.print_const_int` | دالة |
| `روست_ديمانجلير_روست_ف_0_برينتير_برينت_كونست_منطقي` | `rust_demangler.rust_v0.Printer.print_const_bool` | دالة |
| `روست_ديمانجلير_روست_ف_0_برينتير_برينت_كونست_وينت` | `rust_demangler.rust_v0.Printer.print_const_uint` | دالة |
| `روست_ديمانجلير_روست_ف_0_برينتير_برينت_ليفيتيم_فروم_فهرس` | `rust_demangler.rust_v0.Printer.print_lifetime_from_index` | دالة |
| `روست_ديمانجلير_روست_ف_0_برينتير_برينت_مسار` | `rust_demangler.rust_v0.Printer.print_path` | دالة |
| `روست_ديمانجلير_روست_ف_0_برينتير_برينت_مسار_ميب_افتح_جينيريكس` | `rust_demangler.rust_v0.Printer.print_path_maybe_open_generics` | دالة |
| `روست_ديمانجلير_روست_ف_0_برينتير_برينت_نوع` | `rust_demangler.rust_v0.Printer.print_type` | دالة |
| `روست_ديمانجلير_روست_ف_0_برينتير_يت` | `rust_demangler.rust_v0.Printer.eat` | دالة |
| `روست_ديمانجلير_روست_ف_0_برينتير_ين_بيندير` | `rust_demangler.rust_v0.Printer.in_binder` | دالة |
| `روست_ديمانجلير_روست_ف_0_برينتير_ينفاليد` | `rust_demangler.rust_v0.Printer.invalid` | دالة |
| `روست_ديمانجلير_روست_ف_0_ونابل_توف_0_ديمانجل` | `rust_demangler.rust_v0.UnableTov0Demangle` | دالة |
| `روست_ديمانجلير_روست_ف_0_يدينت` | `rust_demangler.rust_v0.Ident` | دالة |
| `روست_ديمانجلير_روست_ف_0_يدينت_أدرج` | `rust_demangler.rust_v0.Ident.insert` | دالة |
| `روست_ديمانجلير_روست_ف_0_يدينت_بونيكود_ديكود` | `rust_demangler.rust_v0.Ident.punycode_decode` | دالة |
| `روست_ديمانجلير_روست_ف_0_يدينت_تري_سمال_بونيكود_ديكود` | `rust_demangler.rust_v0.Ident.try_small_punycode_decode` | دالة |
| `روست_ديمانجلير_روست_ف_0_يدينت_ديسبلي` | `rust_demangler.rust_v0.Ident.display` | دالة |
| `روست_ديمانجلير_روست_ليجاسي_ليجاسي_ديمانجلير` | `rust_demangler.rust_legacy.LegacyDemangler` | دالة |
| `روست_ديمانجلير_روست_ليجاسي_ليجاسي_ديمانجلير_ديمانجل` | `rust_demangler.rust_legacy.LegacyDemangler.demangle` | دالة |
| `روست_ديمانجلير_روست_ليجاسي_ليجاسي_ديمانجلير_سانيتي_تشيك` | `rust_demangler.rust_legacy.LegacyDemangler.sanity_check` | دالة |
| `روست_ديمانجلير_روست_ليجاسي_ليجاسي_ديمانجلير_هل_اسي_بونكتواتيون` | `rust_demangler.rust_legacy.LegacyDemangler.is_ascii_punctuation` | دالة |
| `روست_ديمانجلير_روست_ليجاسي_ليجاسي_ديمانجلير_هل_روست_هاش` | `rust_demangler.rust_legacy.LegacyDemangler.is_rust_hash` | دالة |
| `روست_ديمانجلير_روست_ليجاسي_ليجاسي_ديمانجلير_هل_سيمبول_ليك` | `rust_demangler.rust_legacy.LegacyDemangler.is_symbol_like` | دالة |
| `روست_ديمانجلير_روست_ليجاسي_ونابل_إلى_ليجاسي_ديمانجل` | `rust_demangler.rust_legacy.UnableToLegacyDemangle` | دالة |
| `روست_ديمانجلير_روست_نوع_نوت_فاوند_خطأ` | `rust_demangler.rust.TypeNotFoundError` | دالة |
| `روست_ديمانجلير_مين_ديمانجل` | `rust_demangler.main.demangle` | دالة |
| `روست_ديمانجلير_روست_روست_ديمانجلير_ف0تيب` | `rust_demangler.rust.RustDemangler.V0TYPE` | ثابت |
| `روست_ديمانجلير_روست_روست_ديمانجلير_ليجاسيتيب` | `rust_demangler.rust.RustDemangler.LEGACYTYPE` | ثابت |
