# vr-course 페이지 빌드: src/*.html 조각을 공통 틀로 감싸 루트에 씁니다.
import os, re, json
ROOT = os.path.dirname(os.path.abspath(__file__))
HEAD = '''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Jua&family=IBM+Plex+Sans+KR:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;700&display=swap">
<link rel="stylesheet" href="assets/style.css">
<link rel="stylesheet" href="assets/vr.css">
</head>
<body>
<a class="back" href="./">← 전체 목차</a>
<div class="wrap">
'''
TAIL = '''</div>
{pre}<script src="assets/hl.js"></script>
{post}</body>
</html>
'''
for fn in sorted(os.listdir(os.path.join(ROOT, 'src'))):
    if not fn.endswith('.html'): continue
    src = open(os.path.join(ROOT, 'src', fn), encoding='utf-8').read()
    title = re.search(r'<!--title:(.*?)-->', src).group(1).strip()
    pre = ''.join(re.findall(r'<!--pre-->(.*?)<!--/pre-->', src, re.S))
    post = ''.join(re.findall(r'<!--post-->(.*?)<!--/post-->', src, re.S))
    body = re.sub(r'<!--(title:.*?|pre-->.*?<!--/pre|post-->.*?<!--/post)-->', '', src, flags=re.S).strip()
    head = HEAD.format(title=title)
    if fn == 'index.html': head = head.replace('<a class="back" href="./">← 전체 목차</a>\n', '')
    out = head + body + '\n' + TAIL.format(pre=pre, post=post)
    open(os.path.join(ROOT, fn), 'w', encoding='utf-8').write(out)
    print('built', fn, len(out))
