from pathlib import Path
from playwright.sync_api import sync_playwright

# 按你的项目实际地址修改
URL = "http://127.0.0.1:8081/admin"
PASSWORD = "admin123"
CHROME_PATH = r"C:\Users\ajia\Downloads\playwright-chromium\chrome-win64\chrome.exe"
OUT = Path("admin_smoke_test_output.txt")

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=CHROME_PATH, headless=True)
    page = browser.new_page()
    logs = []

    def on_request(request):
        if "/api/admin/" in request.url:
            logs.append(f"REQ {request.method} {request.url}")

    def on_response(response):
        if "/api/admin/" in response.url:
            logs.append(f"RES {response.status} {response.url}")
            try:
                body = response.text()
                if body:
                    logs.append(f"RES_BODY {body[:1000]}")
            except Exception as error:
                logs.append(f"RES_BODY_ERROR {error}")

    page.on("request", on_request)
    page.on("response", on_response)
    page.on("console", lambda msg: logs.append(f"CONSOLE {msg.type} {msg.text}"))
    page.on("dialog", lambda dialog: (logs.append(f"DIALOG {dialog.type} {dialog.message}"), dialog.accept()))

    page.goto(URL, wait_until="networkidle", timeout=120000)
    page.fill("input", PASSWORD)
    page.get_by_text("进入管理台").click()
    page.wait_for_timeout(3000)

    body_text = page.locator("body").inner_text()
    logs.append("SNAPSHOT 页面文本前1000字:")
    logs.append(body_text[:1000])

    delete_buttons = page.get_by_text("删除帖子")
    logs.append(f"ASSERT 删除帖子按钮数量: {delete_buttons.count()}")

    OUT.write_text("\n".join(logs), encoding="utf-8")
    browser.close()
