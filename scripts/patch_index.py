#!/usr/bin/env python3
"""يحوّل src/index.html (نسخة الويب) إلى www/index.html (نسخة التطبيق التي تعمل بدون إنترنت)."""
import sys
s = open('src/index.html', encoding='utf-8').read()
def rep(a, b):
    global s
    if s.count(a) != 1:
        sys.exit('تعذّر تطبيق التعديل: لم أجد النص التالي مرة واحدة:\n' + a[:80])
    s = s.replace(a, b)
rep("const canLocal=/^file:$/.test(location.protocol);", "const canLocal=/^file:$/.test(location.protocol)||!!window.Capacitor;")
rep("const ZX_URL='https://cdn.jsdelivr.net/npm/@zxing/library@0.20.0/umd/index.min.js';", "const ZX_URL='zxing.min.js';")
rep("const JSPDF_URL='https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js';", "const JSPDF_URL='jspdf.umd.min.js';")
rep("const JSZIP_URL='https://cdnjs.cloudflare.com/ajax/libs/jszip/3.10.1/jszip.min.js';", "const JSZIP_URL='jszip.min.js';")
rep("if('serviceWorker' in navigator&&location.protocol==='https:')navigator.serviceWorker.register('sw.js').catch(function(){});", "")
a = s.index('<link rel="preconnect" href="https://fonts.googleapis.com">')
b = s.index('rel="stylesheet">', s.index('fonts.googleapis.com/css2')) + len('rel="stylesheet">')
s = s[:a] + '<link rel="stylesheet" href="fonts.css">\n<script src="native.js"></script>' + s[b:]
open('www/index.html', 'w', encoding='utf-8').write(s)
print('تم إنشاء www/index.html')
