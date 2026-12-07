# مكتبة ydiff للغة APL

مكتبة ydiff للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ydiff`.

## التثبيت

```
عمار مكتبة تحميل ydiff
```

أو من داخل مشروعك:

```apl
استورد ydiff
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ydiff`، فلازم تكون متسطبة:

```
pip install ydiff
```

## الكلمات اللي بتضيفها

**21 عنصراً عربياً** (الدوال: 21، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يديف_ديف_بارسير` | `ydiff.DiffParser` | دالة |
| `يديف_ديف_بارسير_بارس` | `ydiff.DiffParser.parse` | دالة |
| `يديف_ديف_ماركير` | `ydiff.DiffMarker` | دالة |
| `يديف_ديف_ماركير_ماركوب` | `ydiff.DiffMarker.markup` | دالة |
| `يديف_ماركوب_إلى_باجير` | `ydiff.markup_to_pager` | دالة |
| `يديف_هونك` | `ydiff.Hunk` | دالة |
| `يديف_هونك_ألحق` | `ydiff.Hunk.append` | دالة |
| `يديف_هونك_مديف` | `ydiff.Hunk.mdiff` | دالة |
| `يديف_هونك_هل_كومبليتيد` | `ydiff.Hunk.is_completed` | دالة |
| `يديف_ونيفيد_ديف` | `ydiff.UnifiedDiff` | دالة |
| `يديف_ونيفيد_ديف_بارس_هونك_سطر` | `ydiff.UnifiedDiff.parse_hunk_line` | دالة |
| `يديف_ونيفيد_ديف_بارس_هونك_ميتا` | `ydiff.UnifiedDiff.parse_hunk_meta` | دالة |
| `يديف_ونيفيد_ديف_هل_بيناري_ديفير` | `ydiff.UnifiedDiff.is_binary_differ` | دالة |
| `يديف_ونيفيد_ديف_هل_جديد` | `ydiff.UnifiedDiff.is_new` | دالة |
| `يديف_ونيفيد_ديف_هل_جديد_مسار` | `ydiff.UnifiedDiff.is_new_path` | دالة |
| `يديف_ونيفيد_ديف_هل_فقط_ين_دير` | `ydiff.UnifiedDiff.is_only_in_dir` | دالة |
| `يديف_ونيفيد_ديف_هل_كومون` | `ydiff.UnifiedDiff.is_common` | دالة |
| `يديف_ونيفيد_ديف_هل_هونك_ميتا` | `ydiff.UnifiedDiff.is_hunk_meta` | دالة |
| `يديف_ونيفيد_ديف_هل_ولد` | `ydiff.UnifiedDiff.is_old` | دالة |
| `يديف_ونيفيد_ديف_هل_ولد_مسار` | `ydiff.UnifiedDiff.is_old_path` | دالة |
| `يديف_ونيفيد_ديف_هل_يوف` | `ydiff.UnifiedDiff.is_eof` | دالة |
