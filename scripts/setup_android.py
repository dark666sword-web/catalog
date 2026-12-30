#!/usr/bin/env python3
"""يجهّز مشروع أندرويد المُنشأ تلقائياً: التوقيع، إذن الكاميرا، الأيقونة."""
import os, re, shutil
from PIL import Image, ImageDraw
A = 'android/app/'
shutil.copy('catalog.p12', A + 'catalog.p12')
g = open(A + 'build.gradle').read()
if 'signingConfigs' not in g:
    g = g.replace('    buildTypes {', """    signingConfigs {
        release {
            storeFile file(System.getenv('KEYSTORE_FILE') ?: 'catalog.p12')
            storePassword System.getenv('KEYSTORE_PASSWORD') ?: 'catalog123'
            keyAlias System.getenv('KEY_ALIAS') ?: 'catalog'
            keyPassword System.getenv('KEY_PASSWORD') ?: 'catalog123'
            storeType 'pkcs12'
        }
    }
    buildTypes {""", 1)
    g = re.sub(r'(buildTypes \{\s*release \{)', r'\1\n            signingConfig signingConfigs.release', g, 1)
vc = os.environ.get('RUN_NUMBER', '1')
g = re.sub(r'versionCode \d+', 'versionCode ' + vc, g, 1)
g = re.sub(r'versionName "[^"]*"', 'versionName "1.0.' + vc + '"', g, 1)
open(A + 'build.gradle', 'w').write(g)
m = A + 'src/main/AndroidManifest.xml'
t = open(m).read()
if 'CAMERA' not in t:
    t = t.replace('<uses-permission android:name="android.permission.INTERNET" />', '<uses-permission android:name="android.permission.INTERNET" />\n    <uses-permission android:name="android.permission.CAMERA" />\n    <uses-feature android:name="android.hardware.camera" android:required="false" />')
    open(m, 'w').write(t)
emb = Image.open('scripts/emblem.png').convert('RGB')
R = A + 'src/main/res/'
def on_white(size, ratio):
    c = Image.new('RGBA', (size, size), (255, 255, 255, 255))
    e = emb.resize((int(size * ratio),) * 2, Image.LANCZOS)
    c.paste(e, ((size - e.width) // 2,) * 2)
    return c
for d, l, f in [('mdpi', 48, 108), ('hdpi', 72, 162), ('xhdpi', 96, 216), ('xxhdpi', 144, 324), ('xxxhdpi', 192, 432)]:
    sq = on_white(l, .74); sq.save(f'{R}mipmap-{d}/ic_launcher.png')
    mask = Image.new('L', (l * 4, l * 4), 0); ImageDraw.Draw(mask).ellipse((0, 0, l * 4 - 1, l * 4 - 1), fill=255)
    rd = on_white(l, .66); rd.putalpha(mask.resize((l, l), Image.LANCZOS)); rd.save(f'{R}mipmap-{d}/ic_launcher_round.png')
    on_white(f, .56).save(f'{R}mipmap-{d}/ic_launcher_foreground.png')
open(R + 'values/ic_launcher_background.xml', 'w').write('<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <color name="ic_launcher_background">#FFFFFF</color>\n</resources>\n')
print('تم تجهيز مشروع أندرويد')
