"""Kiểm tra nhanh giao diện bằng trình duyệt (không chạm vào game thật).

Cách chạy:  python3 tools/smoke.py [đường-dẫn-script]   (mặc định: script trong repo)
Cần: pip install playwright && playwright install chromium   (hoặc đặt biến CHROME=/đường/dẫn/chrome)
Kết quả: ảnh chụp trong tools/out/, mã thoát khác 0 nếu có lỗi JavaScript hoặc bước kiểm tra nào hỏng.
"""
import asyncio, os, pathlib, shutil, sys, tempfile
from playwright.async_api import async_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRIPT = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT / "Kenrori-Skyfarer-Assistant.user.js"
OUT = ROOT / "tools" / "out"
VIEWPORTS = {"mobile": (390, 844), "desktop": (1280, 800)}
fails = []

def check(ok, msg):
    print(("  OK   " if ok else "  FAIL ") + msg)
    if not ok: fails.append(msg)

async def run(p, name, size):
    tmp = pathlib.Path(tempfile.mkdtemp())
    (tmp / "tools").mkdir()
    shutil.copy(ROOT / "tools" / "harness.html", tmp / "tools" / "harness.html")
    shutil.copy(SCRIPT, tmp / "Kenrori-Skyfarer-Assistant.user.js")
    url = (tmp / "tools" / "harness.html").as_uri()
    kw = {"executable_path": os.environ["CHROME"]} if os.environ.get("CHROME") else {}
    b = await p.chromium.launch(**kw)
    print(f"[{name} {size[0]}x{size[1]}]")
    # 1) Trang thường: Assistant được dựng
    pg = await b.new_page(viewport={"width": size[0], "height": size[1]})
    errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
    await pg.goto(url); await pg.wait_for_timeout(1200)
    check(await pg.evaluate("!!document.getElementById('kenrori-assistant')"), "trang thường: Assistant có mặt")
    await pg.screenshot(path=str(OUT / f"{name}-1-hud.png"))
    # 2) Mở cài đặt Farm từ HUD
    await pg.evaluate("document.dispatchEvent(new CustomEvent('kenrori:settings',{detail:'farm'}))")
    await pg.wait_for_timeout(400)
    check(await pg.evaluate("!!document.querySelector('#bm-set-wrap')"), "mở cài đặt Farm")
    await pg.screenshot(path=str(OUT / f"{name}-2-settings.png"))
    await pg.evaluate("document.querySelector('#bm-set-wrap [data-a=\"close\"]').click()")
    await pg.wait_for_timeout(300)
    check(await pg.evaluate("!document.querySelector('#bm-set-wrap')"), "đóng cài đặt")
    # 3) Mở Assistant (giống nút trên HUD)
    await pg.evaluate("document.dispatchEvent(new CustomEvent('kenrori:assistant:open',{detail:'overview'}))")
    await pg.wait_for_timeout(500)
    vis = "!document.getElementById('kenrori-assistant').shadowRoot.querySelector('#panel').hidden"
    check(await pg.evaluate(vis), "Assistant mở")
    await pg.screenshot(path=str(OUT / f"{name}-3-assistant.png"))
    # 4) Từ Assistant mở cài đặt Farm rồi Quay lại -> về Assistant, không chồng 2 khung
    await pg.evaluate("document.dispatchEvent(new CustomEvent('kenrori:settings',{detail:'finder'}))")
    await pg.wait_for_timeout(400)
    check(await pg.evaluate("!!document.querySelector('#bm-set-wrap')") and not await pg.evaluate(vis), "cài đặt mở, Assistant tạm ẩn (một khung)")
    await pg.screenshot(path=str(OUT / f"{name}-4-settings-from-assistant.png"))
    await pg.evaluate("document.querySelector('#bm-set-wrap [data-a=\"close\"]').click()")
    await pg.wait_for_timeout(400)
    check(await pg.evaluate(vis), "Quay lại -> Assistant hiện lại")
    check(not errs, "không lỗi JavaScript" + ("" if not errs else ": " + " | ".join(errs[:3])))
    await pg.close()
    # 5) Trang trận đấu: Assistant KHÔNG dựng sẵn, chỉ dựng khi được gọi
    pg = await b.new_page(viewport={"width": size[0], "height": size[1]})
    errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
    await pg.goto(url + "#raid_multi/1234567890"); await pg.wait_for_timeout(1200)
    has = "!!document.getElementById('kenrori-assistant')"
    check(not await pg.evaluate(has), "trang trận: Assistant chưa dựng")
    await pg.evaluate("document.dispatchEvent(new CustomEvent('kenrori:assistant:probe'))")
    await pg.wait_for_timeout(300)
    check(await pg.evaluate(has), "trang trận: gọi Assistant -> dựng ngay")
    check(not errs, "trang trận: không lỗi JavaScript" + ("" if not errs else ": " + " | ".join(errs[:3])))
    await pg.close(); await b.close()

async def main():
    OUT.mkdir(parents=True, exist_ok=True)
    async with async_playwright() as p:
        for n, s in VIEWPORTS.items(): await run(p, n, s)
    print("\nKẾT QUẢ:", "TẤT CẢ OK" if not fails else f"{len(fails)} lỗi")
    sys.exit(1 if fails else 0)

asyncio.run(main())
