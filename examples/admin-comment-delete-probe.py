from pathlib import Path
from playwright.sync_api import sync_playwright

# 这个例子是 probe，不是标准 happy path。
# 它更适合排查“评论删除为什么没反应”。
URL = "http://127.0.0.1:8081/admin"
PASSWORD = "admin123"
CHROME_PATH = r"C:\Users\ajia\Downloads\playwright-chromium\chrome-win64\chrome.exe"
OUT = Path("admin_comment_delete_probe.txt")

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=CHROME_PATH, headless=True)
    page = browser.new_page(viewport={"width": 1440, "height": 1600})
    logs = []

    def on_request(request):
        if "/api/admin/" in request.url or "/api/comments" in request.url or "/api/posts" in request.url:
            logs.append(f"REQ {request.method} {request.url}")
            if request.post_data:
                logs.append(f"REQ_BODY {request.post_data[:800]}")

    def on_response(response):
        if "/api/admin/" in response.url or "/api/comments" in response.url or "/api/posts" in response.url:
            logs.append(f"RES {response.status} {response.url}")
            try:
                body = response.text()
                if body:
                    logs.append(f"RES_BODY {body[:1200]}")
            except Exception as error:
                logs.append(f"RES_BODY_ERROR {error}")

    page.on("request", on_request)
    page.on("response", on_response)
    page.on("console", lambda msg: logs.append(f"CONSOLE {msg.type} {msg.text}"))
    page.on("dialog", lambda dialog: (logs.append(f"DIALOG {dialog.type} {dialog.message}"), dialog.accept()))

    page.goto(URL, wait_until="networkidle", timeout=120000)
    page.fill("input", PASSWORD)
    page.get_by_text("进入管理台").click()
    page.wait_for_timeout(4000)

    logs.append("SNAPSHOT 页面文本前1500字:")
    logs.append(page.locator("body").inner_text()[:1500])

    delete_button = page.get_by_text("删除", exact=True).last
    logs.append(f"ASSERT 评论删除按钮可见: {delete_button.is_visible()}")
    logs.append(f"SNAPSHOT 评论删除按钮坐标: {delete_button.bounding_box()}")

    delete_button.click(force=True)
    page.wait_for_timeout(2000)

    logs.append("SNAPSHOT 第一次点击后页面文本前1500字:")
    logs.append(page.locator("body").inner_text()[:1500])

    confirm_button = page.get_by_text("删除", exact=True).last
    logs.append(f"ASSERT 确认删除按钮可见: {confirm_button.is_visible()}")
    logs.append(f"SNAPSHOT 确认删除按钮坐标: {confirm_button.bounding_box()}")
    confirm_button.click(force=True)
    page.wait_for_timeout(4000)

    logs.append("SNAPSHOT 确认删除后页面文本前1500字:")
    logs.append(page.locator("body").inner_text()[:1500])

    OUT.write_text("\n".join(logs), encoding="utf-8")
    browser.close()
