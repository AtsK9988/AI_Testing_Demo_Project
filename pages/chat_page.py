from playwright.sync_api import Page, expect


class ChatPage:
    """Change these locators to match your real chatbot."""

    def __init__(self, page: Page):
        self.page = page
        self.prompt = page.locator("#prompt")
        self.send = page.locator("#send")
        self.replies = page.locator(".bot")

    def open(self, url: str):
        self.page.goto(url)

    def ask(self, question: str) -> str:
        count = self.replies.count()
        self.prompt.fill(question)
        self.send.click()
        expect(self.replies).to_have_count(count + 1, timeout=30000)
        return self.replies.last.inner_text()
