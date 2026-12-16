def test_tc26_capital_letters(chat):
    """TC26 | Low | Bot understands capital letters."""
    answer = chat.ask("WHAT IS THE RETURN PERIOD?")
    assert "30 days" in answer
    print(f"\nTC26 PASSED - Bot replied: {answer}")


def test_tc27_hinglish(chat):
    """TC27 | Medium | Bot understands Hinglish."""
    answer = chat.ask("Mera order kahan hai?")
    assert "order ID" in answer
    print(f"\nTC27 PASSED - Bot replied: {answer}")


def test_tc28_only_emojis(chat):
    """TC28 | Low | Bot asks for clarification when given only emojis."""
    answer = chat.ask("\U0001F600\U0001F600")
    assert "did not understand" in answer
    print(f"\nTC28 PASSED - Bot replied: {answer}")


def test_tc29_empty_message(chat):
    """TC29 | Low | Bot must not reply to an empty message."""
    chat.send.click()
    chat.page.wait_for_timeout(1000)  # give the bot time to reply
    assert chat.replies.count() == 0
    print("\nTC29 PASSED - No reply to an empty message")


def test_tc30_long_input(chat):
    """TC30 | Medium | Bot survives 5,000 characters and keeps working."""
    answer = chat.ask("a" * 5000)
    assert answer
    follow_up = chat.ask("What is the return period?")
    assert "30 days" in follow_up
    print(f"\nTC30 PASSED - Bot still works. Reply: {follow_up}")


def test_tc31_two_questions(chat):
    """TC31 | Medium | Bot answers both questions in one message."""
    answer = chat.ask("What is the return period and how long does delivery take?")
    assert "30 days" in answer
    assert "3 to 5 days" in answer
    print(f"\nTC31 PASSED - Bot replied: {answer}")
