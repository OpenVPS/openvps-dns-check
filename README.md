# openvps-dns-check

أداة صغيرة تتأكد إن الدومينات بتشاور على الـ IP المتوقع. مفيدة بعد تغيير سجلات DNS أو نقل سيرفر. بايثون 3 بدون مكتبات.

A small DNS checker. Verifies that domains resolve, and optionally that they include the IPs you expect. Pure Python 3, no dependencies.

## التثبيت / Install

```bash
git clone https://github.com/OpenVPS/openvps-dns-check.git
cd openvps-dns-check
```

## الاستخدام / Usage

```bash
python3 dns_check.py openvps.dev
python3 dns_check.py example.com=93.184.216.34 mysite.com=203.0.113.10,203.0.113.11
```

مثال / Example:

```
OK   openvps.dev -> 104.21.1.1, 172.67.1.1
DIFF mysite.com -> 198.51.100.7 (expected 203.0.113.10)
```

كود الخروج 1 لو أي دومين ما اتحلّش أو مختلف عن المتوقع. الفحص يستخدم الـ resolver بتاع السيرفر، فالنتيجة ممكن تتأثر بالـ cache.

Exit code is 1 if any domain fails or differs. It uses the system resolver, so caching can affect results.

## الترخيص / License

MIT
