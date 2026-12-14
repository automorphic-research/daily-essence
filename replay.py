"""Render a retrospective public-release timeline. Never infer feed arrival."""
import json
import re
from html import escape
from pathlib import Path

from digest import instant, write_once

ROOT = Path(__file__).resolve().parent


def load_events():
    return json.loads((ROOT / "examples/fomc.json").read_text(encoding="utf-8"))


def visible(events, at):
    deadline = instant(at)
    return sorted((e for e in events if instant(e["published"]) <= deadline),
                  key=lambda e: instant(e["published"]))


def render(events):
    events = sorted(events, key=lambda e: instant(e["published"]))
    tabs, panels = [], []
    for n, event in enumerate(events, 1):
        if not re.fullmatch(r"https://www\.federalreserve\.gov/newsevents/pressreleases/monetary[0-9]{8}a\.htm", event["url"]):
            raise ValueError("Unexpected release URL")
        stamp = instant(event["published"])
        if len(visible(events, event["published"])) != n:
            raise ValueError("Duplicate instant")
        tabs.append(f'<input type="radio" name="time" id="t{n}" {"checked" if n == 1 else ""}>'
                    f'<label for="t{n}">{stamp:%m.%d}　{stamp:%H:%M} UTC</label>')
        panels.append(f"""<details open class="e{n}">
<summary>{stamp:%Y.%m.%d}　{escape(event['title'])}</summary>
<p>{escape(event['fact'])}</p>
<a href="{event['url']}" target="_blank" rel="noopener">Federal Reserve ↗　{escape(event['locator'])}</a>
</details>""")
    rules = "".join(f"#t{i}:checked ~ .e{j}{{display:none}}" for i in range(1,len(events)) for j in range(i+1,len(events)+1))
    return """<!doctype html><html lang="zh-Hant"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Daily Essence · 九月的會議，十月的證據</title>
<style>
*{box-sizing:border-box}body{max-width:860px;margin:5vh auto;padding:0 5%;background:#f8f6ef;color:#24231f;font:17px/1.75 system-ui}
header,footer{border-block:1px solid #bdb7ab;padding:12px 0;display:flex;justify-content:space-between;flex-wrap:wrap;font:14px/1.8 monospace}
h1,h2,summary{font:normal 26px/1.4 Georgia,SimSun,serif}h1{font-size:clamp(33px,5vw,55px);margin-bottom:12px}
b,a{color:#904123}a,small,footer{font-size:14px}label{display:inline-block;margin:4px 4px 16px 0;padding:10px 14px;background:#e9e5da;cursor:pointer;font:14px monospace}
input{position:absolute;opacity:0;width:1px}input:focus-visible+label{outline:3px solid #b85531}input:checked+label{color:white;background:#282823}
details{border-top:1px solid #bbb6aa;padding:20px 0}summary{cursor:pointer;font-size:22px}
aside{background:#ece7da;padding:18px;margin:22px 0}footer{margin-top:38px}
""" + rules + """</style>
<header>DAILY ESSENCE　 /　 001 <b>歷史回顧　·　內部樣刊</b></header>
<h1>九月的會議，十月的證據</h1>
<p>如果一份報告聲稱在 9 月 18 日當天讀過那次會議的正式紀要，你會先查哪個日期？</p>
<aside><b>試試把時鐘往前調。</b> 選一個時間，只有在該時點已到官方發布時間的文件才會出現在下方。點開來源，可以直接核對原文。</aside>
<main>""" + "".join(tabs + panels) + """</main>
<h2>研究者的核對方法</h2>
<p>分別保存會議日期、文件公布時間和系統首次收到的時間。若資料庫只有會議日期，便無法據此認定當天可用。即使市場已猜到內容，仍不能提前引用後來才公開的文件。</p>
<p><b>如何推翻這個判斷？</b> 找到同一版本紀要更早公開的官方存檔，並核對版本、時區和時間戳。新聞推測與另一份文件都不夠。</p>
<footer>Automorphic Research　·　得一研究<br>2026-12-14 回顧製作，未經獨立編審。<br>僅重建官方發布順序，無歷史接收紀錄，不作回測輸入。</footer></html>"""


if __name__ == "__main__":
    write_once(ROOT / "sample/fomc.html", render(load_events()))
