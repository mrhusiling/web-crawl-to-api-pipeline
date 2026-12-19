[English](README.md) | [简体中文](README.zh-CN.md) | [العربية](README.ar.md)

<div dir="rtl">

# خط أنابيب زحف الويب وكشف التغييرات بـ SHA-256 والدفع إلى API مع إعادة المحاولة

</div>

[![CI](https://github.com/mrhusiling/web-crawl-to-api-pipeline/actions/workflows/ci.yml/badge.svg)](https://github.com/mrhusiling/web-crawl-to-api-pipeline/actions/workflows/ci.yml)
[![Live Portfolio](https://img.shields.io/badge/Interactive_Portfolio-mrhusiling.github.io-059669?style=flat-square)](https://mrhusiling.github.io/#demo-scraper)
[![NDA Privacy](https://img.shields.io/badge/Privacy-NDA_Masked_(**)-0B132B?style=flat-square)](https://github.com/mrhusiling)

<div dir="rtl">

> **زاحف HTML خفيف يزيل أكواد السكربت والضوضاء، يتتبع تغييرات المحتوى عبر تجزئة SHA-256 في SQLite لتجنب الرفع المكرر، ويدفع التحديثات لـ API مع تأخير تصاعدي عند الأخطاء.**

---

## عرض التنفيذ الحي ومعاينة النتائج

</div>

![Live Execution Demo](assets/demo.gif)

<div dir="rtl">

### قبل المعالجة ← بعد المعالجة (مخرجات معتمدة)

</div>

![Before and After Preview](assets/preview.png)

<div dir="rtl">

> **ملاحظة الخصوصية (NDA):** تم إخفاء جميع أسماء الشركات والنطاقات والمعرفات التجريبية بالرمز `**`، ولا يحتوي المستودع على أي مفاتيح API أو روابط خاصة.

---

## لمن هذا الحل وما المشكلات التي يعالجها؟

| الفئة المستهدفة | المشكلة اليدوية | النتيجة المؤتمتة |
| :--- | :--- | :--- |
| **فرق أدلة الشركات والكتالوجات** | إعادة رفع الصفحات غير المتغيرة يومياً يهدر الموارد وحصص API | مقارنة تجزئة SHA-256 في SQLite تتخطى المحتوى الثابت تلقائياً |
| **مطورو التكامل البرمجي** | أخطاء `429` و `503` العابرة توقف مهام المزامنة فجأة | آلية إعادة المحاولة الأسية تتعافى تلقائياً من الأخطاء المؤقتة |
| **بيئات التشغيل المقيدة** | صعوبة تثبيت مكتبات C مثل `lxml` في بعض الخوادم | محلل HTML مدمج في مكتبة بايثون القياسية بدون تعقيد |

---

## المزايا ومخطط سير العمل

</div>

```mermaid
flowchart LR
    A["Public Target Pages"] --> B["CleanHTMLParser + Same-Host Priority Links"]
    B --> C["SHA-256 Hash vs SQLite State"]
    C -- "Unchanged" --> D["Skip API Call"]
    C -- "Created / Updated" --> E["POST with Exponential Backoff (429/5xx)"]
    E & D --> F["Styled .xlsx + utf-8-sig Sync Ledger"]
```

<div dir="rtl">

- **تحليل نظيف بالاعتماد على المكتبة القياسية:** إزالة السكربت والضوضاء بدون مكتبات معقدة.
- **تصفية الروابط لنفس النطاق:** استبعاد الروابط الخارجية وتفضيل صفحات المنتجات والخدمات.
- **سجل تغييرات عبر SQLite:** تمييز دقيق لحالات `CREATED` و `UPDATED` و `UNCHANGED`.
- **تقارير Excel للتدقيق:** حفظ سجل المزامنة الكامل في `.xlsx` و `utf-8-sig` `.csv`.

---

## مقتطف من الكود الأساسي

</div>

```python
row = conn.execute("SELECT content_hash FROM crawl_state WHERE slug = ?", (item["slug"],)).fetchone()
if row and row[0] == item["content_hash"]:
    return "UNCHANGED"
```

<div dir="rtl">

---

## التشغيل السريع والاختبارات الآلية

</div>

```bash
pip install -r requirements.txt
python crawler_pipeline.py --output-dir out
python -m unittest discover -s tests -v
```

<div dir="rtl">

---

## هل ترغب في معاينة مجانية على بياناتك؟

أرسل 1–2 عينة عبر [mrhusiling.github.io](https://mrhusiling.github.io#estimator) أو البريد `mr.husiling@gmail.com` للحصول على **معاينة مجانية من 20 صفاً** قبل الطلب.

</div>
