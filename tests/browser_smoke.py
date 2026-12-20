"""Exercise the built starter at a project subpath in Chromium."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import os
import shutil
import tempfile
import threading
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def main():
    screenshots = ROOT / "browser-checks"
    screenshots.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as temporary:
        shutil.copytree(ROOT / "dist", Path(temporary) / "example-tool")
        server = ThreadingHTTPServer(("127.0.0.1", 0), partial(QuietHandler, directory=temporary))
        threading.Thread(target=server.serve_forever, daemon=True).start()
        try:
            with sync_playwright() as p:
                browser = p.chromium.launch(executable_path=os.environ.get("CHROME_BIN"))
                page = browser.new_page(viewport={"width": 1280, "height": 1000})
                errors = []
                page.on("pageerror", lambda error: errors.append(str(error)))
                page.goto(f"http://127.0.0.1:{server.server_port}/example-tool/")
                page.get_by_role("link", name="Internet Promotion Cost Calculator").click()
                assert "$70.62" in page.locator("#target").inner_text()
                assert "$65.00 setup" in page.locator("#extras1").inner_text()
                page.get_by_role("button", name="Compare 36 months").click()
                assert "35–36" in page.locator("#periods").inner_text()
                assert "Month 36 · A ahead by $15.00" == page.locator("#difference").inner_text()
                page.locator("#reader").press("ArrowLeft")
                assert "Month 35 · A ahead by $5.00" == page.locator("#difference").inner_text()
                page.locator("#bars span").nth(11).click()
                assert "Month 12 · B ahead by $225.00" == page.locator("#difference").inner_text()
                assert page.locator("#months").input_value() == "36"
                assert "A by $15.00" in page.locator("#periods").inner_text()
                page.set_viewport_size({"width": 320, "height": 760})
                assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth")
                page.locator("#months").fill("")
                assert not page.locator("#changes").is_visible()
                page.get_by_role("button", name="Compare 24 months").click()
                page.set_viewport_size({"width": 1280, "height": 1000})
                page.locator("#monthly0").fill("100")
                assert "Switch internet plans saves" in page.locator("#headline").inner_text()
                page.locator("#add").click()
                assert page.locator("#ranked li").count() == 3
                assert page.locator("#other").inner_text() == "C bill"
                page.get_by_role("button",name="Remove this offer").click()
                page.locator("#save").click()
                assert page.locator("#load").is_visible()
                page.get_by_role("link",name="Mobile Device Financing vs BYOD Calculator").click()
                assert "BYOD" in page.locator("h1").inner_text()
                assert page.locator("#name0").input_value() == "Bring your own phone"
                page.locator("#load").click()
                assert page.locator("#monthly0").input_value() == "100"
                page.screenshot(path=str(screenshots / "desktop.png"), full_page=True)
                page.set_viewport_size({"width": 390, "height": 844})
                assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth")
                page.screenshot(path=str(screenshots / "mobile.png"), full_page=True)
                page.goto(f"http://127.0.0.1:{server.server_port}/example-tool/")
                page.locator("#fresh").click()
                assert page.locator("#setup1").input_value() == "0"
                assert page.locator("#promoMonths1").input_value() == "0"
                assert page.locator("#credit1").input_value() == "0"
                page.locator("#add").click()
                page.locator("#add").click()
                page.locator("#offers summary").first.click()
                page.locator("#creditMonth0").fill("")
                page.get_by_role("button", name="Remove this offer").first.click()
                assert page.locator("#offers fieldset").count() == 3
                assert page.locator("#creditMonth0").input_value() == ""
                assert not page.locator("#signal").is_visible()
                page.locator("#creditMonth0").fill("1")
                assert page.locator("#signal").is_visible()
                assert page.locator("#name2").input_value() == "Offer D"
                assert not errors, errors
                browser.close()
            print("Browser checks passed for root, preset and mobile layout")
        finally:
            server.shutdown()


if __name__ == "__main__":
    main()
