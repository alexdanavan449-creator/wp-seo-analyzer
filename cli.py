#!/usr/bin/env python3
"""
WP SEO Analyzer - ابزار خط فرمان برای بررسی موارد پایه سئو در یک صفحه وب.

نمونه استفاده:
    python cli.py https://example.com
    python cli.py https://example.com --output report.html
"""

import argparse
import sys

from seo_analyzer.analyzer import SEOAnalyzer
from seo_analyzer.report import print_console_report, generate_html_report


def main():
    parser = argparse.ArgumentParser(
        description="بررسی موارد پایه سئو برای یک آدرس وب (به‌ویژه سایت‌های وردپرسی)."
    )
    parser.add_argument("url", help="آدرس صفحه‌ای که باید بررسی شود، مثل https://example.com")
    parser.add_argument(
        "--output",
        help="مسیر فایل خروجی HTML (اختیاری). اگر مشخص نشود فقط در ترمینال نمایش داده می‌شود.",
        default=None,
    )

    args = parser.parse_args()

    url = args.url
    if not url.startswith("http"):
        url = "https://" + url

    print(f"در حال بررسی: {url} ...\n")

    try:
        analyzer = SEOAnalyzer(url)
        result = analyzer.run()
    except Exception as exc:
        print(f"خطا در دریافت یا تحلیل صفحه: {exc}", file=sys.stderr)
        sys.exit(1)

    print_console_report(result)

    if args.output:
        html = generate_html_report(result)
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(html)
        print(f"\nگزارش HTML در فایل «{args.output}» ذخیره شد.")


if __name__ == "__main__":
    main()
