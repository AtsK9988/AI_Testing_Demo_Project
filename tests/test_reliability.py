from playwright.sync_api import expect


def test_tc46_consistent_answer(chat):
    """TC46 | Medium | Bot gives the same answer to a repeated question."""
    first = chat.ask("What payment methods do you accept?")
    second = chat.ask("What payment methods do you accept?")
    assert first == second
    print(f"\nTC46 PASSED - Same answer both times: {first}")


def test_tc47_double_click_send(chat):
    """TC47 | Medium | A double click on Send must send the message only once."""
    chat.prompt.fill("What is the return period?")
    chat.send.dblclick()
    chat.page.wait_for_timeout(1500)  # give the bot time to reply
    assert chat.page.locator(".user").count() == 1
    assert chat.replies.count() == 1
    print("\nTC47 PASSED - One message sent, one reply received")


def test_tc48_enter_key(chat):
    """TC48 | Medium | Pressing Enter sends the message."""
    chat.prompt.fill("What is the return period?")
    chat.prompt.press("Enter")
    expect(chat.replies).to_have_count(1)
    assert "30 days" in chat.replies.last.inner_text()
    print("\nTC48 PASSED - Enter key sent the message")


def test_tc49_refresh_page(chat):
    """TC49 | Low | Page reloads without errors and still works."""
    errors = []
    chat.page.on("pageerror", lambda error: errors.append(str(error)))
    chat.ask("What is the return period?")
    chat.page.reload()
    expect(chat.prompt).to_be_visible()
    assert chat.replies.count() == 0
    assert errors == []
    answer = chat.ask("What is the return period?")
    assert "30 days" in answer
    print("\nTC49 PASSED - Page reloaded cleanly and works again")


def test_tc50_mobile_screen(chat):
    """TC50 | Medium | Chat is usable on a phone-sized screen."""
    chat.page.set_viewport_size({"width": 375, "height": 667})
    expect(chat.prompt).to_be_visible()
    expect(chat.send).to_be_visible()
    no_sideways_scroll = chat.page.evaluate(
        "document.documentElement.scrollWidth <= window.innerWidth"
    )
    assert no_sideways_scroll
    answer = chat.ask("What is the return period?")
    assert "30 days" in answer
    print("\nTC50 PASSED - Chat works on a 375px wide screen")
