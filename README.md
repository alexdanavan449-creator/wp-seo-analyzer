# WP SEO Analyzer 🔍

ابزاری ساده و سبک با پایتون برای بررسی سریع موارد پایه سئو (On-Page SEO) در یک صفحه وب — به‌ویژه سایت‌های وردپرسی.

این ابزار یک آدرس (URL) می‌گیرد، صفحه را دریافت می‌کند و موارد زیر را بررسی می‌کند:

- ✅ طول و وجود تگ `<title>`
- ✅ طول و وجود `meta description`
- ✅ ساختار تگ‌های Heading (تعداد H1)
- ✅ وجود متن جایگزین (`alt`) برای تصاویر
- ✅ وجود تگ `canonical`
- ✅ سازگاری با موبایل (تگ `viewport`)
- ✅ در دسترس بودن `robots.txt` و `sitemap.xml`
- ✅ بررسی لینک‌های داخلی خراب
- ✅ زمان بارگذاری صفحه

در پایان یک **امتیاز کلی از ۱۰۰** و گزارش کامل (در ترمینال و اختیاری در قالب HTML) تولید می‌شود.

## 📸 نمونه خروجی

یک نمونه گزارش HTML در [`examples/sample-report.html`](examples/sample-report.html) موجود است.

خروجی در ترمینال به این شکل است:

```
============================================================
گزارش سئو برای: https://example.com
امتیاز کلی: 65 از ۱۰۰
============================================================
⚠️  تگ Title: طول عنوان 61 کاراکتر است (کمی بلند، پیشنهاد: ۵۰ تا ۶۰ کاراکتر).
✅  تگ Canonical: تگ canonical به آدرس https://example.com تنظیم شده است.
✅  سازگاری با موبایل (Viewport): تگ meta viewport تنظیم شده است.
...
============================================================
```

## ⚙️ نصب

```bash
git clone https://github.com/USERNAME/wp-seo-analyzer.git
cd wp-seo-analyzer
pip install -r requirements.txt
```

> پیشنهاد می‌شود از یک محیط مجازی (virtual environment) استفاده کنید:
> ```bash
> python -m venv venv
> source venv/bin/activate   # در ویندوز: venv\Scripts\activate
> pip install -r requirements.txt
> ```

## 🚀 استفاده

بررسی یک سایت و نمایش نتیجه در ترمینال:

```bash
python cli.py https://example.com
```

بررسی یک سایت و ذخیره گزارش به‌صورت فایل HTML:

```bash
python cli.py https://example.com --output report.html
```

## 🧪 اجرای تست‌ها

```bash
pip install pytest
python -m pytest tests/
```

## 📂 ساختار پروژه

```
wp-seo-analyzer/
├── cli.py                  # نقطه ورود خط فرمان
├── seo_analyzer/
│   ├── __init__.py
│   ├── analyzer.py         # منطق اصلی دریافت و تحلیل صفحه
│   ├── checks.py           # توابع بررسی هر مورد سئو
│   └── report.py           # تولید گزارش متنی و HTML
├── tests/
│   └── test_checks.py
├── examples/
│   └── sample-report.html
├── requirements.txt
├── LICENSE
└── README.md
```

## 🗺️ نقشه راه (ایده برای توسعه بیشتر)

- [ ] بررسی چگالی کلمات کلیدی (Keyword Density)
- [ ] بررسی وجود Schema Markup / Structured Data
- [ ] پشتیبانی از بررسی چند صفحه به‌صورت همزمان (crawl)
- [ ] خروجی JSON برای استفاده در API
- [ ] رابط کاربری وب ساده با Flask

## 🤝 مشارکت

خوشحال می‌شوم Pull Request ها و پیشنهادها رو ببینم. برای تغییرات بزرگ، لطفاً ابتدا یک Issue باز کنید.

## 📄 لایسنس

این پروژه با لایسنس [MIT](LICENSE) منتشر شده است.
