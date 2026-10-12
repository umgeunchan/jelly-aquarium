"""Wrap index.html (the artifact source, which has no <head>) into a standalone page at docs/index.html for GitHub Pages."""
from pathlib import Path

root = Path(__file__).parent
src = (root / "index.html").read_text(encoding="utf-8")

split = src.index("</style>") + len("</style>")
head_part, body_part = src[:split], src[split:]

page = f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no, viewport-fit=cover">
<meta name="theme-color" content="#061522">
<meta name="description" content="작은 흰동가리 젤리를 합쳐 고래까지 키우는 편안한 ASMR 물리 게임">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta property="og:title" content="젤리 어항">
<meta property="og:description" content="작은 흰동가리 젤리를 합쳐 고래까지 키우는 편안한 ASMR 물리 게임">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Ctext y='.9em' font-size='90'%3E%F0%9F%90%A0%3C/text%3E%3C/svg%3E">
{head_part}
</head>
<body>
{body_part}
</body>
</html>
"""

out = root / "docs" / "index.html"
out.parent.mkdir(exist_ok=True)
out.write_text(page, encoding="utf-8")
print(f"wrote {out}")
