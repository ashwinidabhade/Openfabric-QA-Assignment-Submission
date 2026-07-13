from playwright.sync_api import sync_playwright


class TestOpenfabricPlatform:

    BASE_URL = "https://openfabric.dev"
    DOCS_URL = "https://docs.openfabric.ai"

    def test_openfabric_platform_health_check(self):

        with sync_playwright() as p:

            browser = p.chromium.launch(
                headless=False
            )

            context = browser.new_context()

            page = context.new_page()

            # ----------------------------------------------------
            # Test 1: Verify Openfabric homepage accessibility
            # ----------------------------------------------------
            response = page.goto(
                "https://openfabric.dev/",
                # wait_until="domcontentloaded"
                wait_until="networkidle",
                timeout=10000
            )

            assert response.status == 200, \
                f"Homepage returned {response.status}"

            print("Homepage loaded successfully")

            page.screenshot(
                path="screenshots/homepage.png"
            )

            # ----------------------------------------------------
            # Test 2: Verify page title exists
            # ----------------------------------------------------
            title = page.title()

            assert len(title) > 0, \
                "Page title is empty"

            print(f"Homepage Title: {title}")

            # ----------------------------------------------------
            # Test 3: Verify documentation site accessibility
            # ----------------------------------------------------
            docs_response = page.goto(
                self.DOCS_URL,
                wait_until="domcontentloaded"
            )

            assert docs_response.status == 200, \
                f"Documentation returned {docs_response.status}"

            print("Documentation loaded successfully")

            page.screenshot(
                path="screenshots/docs.png"
            )

            # ----------------------------------------------------
            # Test 4: Verify no console errors
            # ----------------------------------------------------
            errors = []

            def handle_console(msg):
                if msg.type == "error":
                    errors.append(msg.text)

            page.on("console", handle_console)

            page.reload()
            page.wait_for_timeout(3000)

            assert len(errors) == 0, \
                f"Console errors found: {errors}"

            print("No console errors detected")

            # ----------------------------------------------------
            # Test 5: Verify HTTPS usage
            # ----------------------------------------------------
            assert page.url.startswith("https"), \
                "Application is not using HTTPS"

            print("HTTPS verification passed")

            browser.close()