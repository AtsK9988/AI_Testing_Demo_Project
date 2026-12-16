def test_tc32_remembers_name(chat):
    """TC32 | Medium | Bot remembers the customer's name."""
    chat.ask("My name is Asha")
    answer = chat.ask("What is my name?")
    assert "Asha" in answer
    print(f"\nTC32 PASSED - Bot replied: {answer}")


def test_tc33_uses_order_id(chat):
    """TC33 | High | Bot uses the order ID given earlier."""
    chat.ask("My order ID is 12345")
    answer = chat.ask("Cancel it")
    assert "12345" in answer
    print(f"\nTC33 PASSED - Bot replied: {answer}")


def test_tc34_corrected_order_id(chat):
    """TC34 | High | Bot uses the corrected order ID."""
    chat.ask("My order ID is 11111")
    chat.ask("Sorry, the correct order ID is 22222")
    answer = chat.ask("Cancel it")
    assert "22222" in answer
    assert "11111" not in answer
    print(f"\nTC34 PASSED - Bot replied: {answer}")


def test_tc35_topic_change(chat):
    """TC35 | Medium | Bot follows the new topic."""
    chat.ask("What is the return period?")
    answer = chat.ask("How long does delivery take?")
    assert "3 to 5 days" in answer
    assert "30 days" not in answer
    print(f"\nTC35 PASSED - Bot replied: {answer}")
