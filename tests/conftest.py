import os
from pathlib import Path

import pytest
from dotenv import load_dotenv

from pages.chat_page import ChatPage

load_dotenv()
DEMO = (Path(__file__).parent.parent / "demo_app" / "chatbot.html").as_uri()


@pytest.fixture
def chat(page):
    chat_page = ChatPage(page)
    chat_page.open(os.getenv("CHAT_URL") or DEMO)
    return chat_page
