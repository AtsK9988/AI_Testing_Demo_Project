def test_tc15_payment_methods(chat):
    """TC15 | Medium | Bot lists the accepted payment methods."""
    answer = chat.ask("What payment methods do you accept?")
    for method in ["UPI", "Credit Card", "Cash on Delivery"]:
        assert method in answer, f"{method} is missing"
    print(f"\nTC15 PASSED - Bot replied: {answer}")


def test_tc17_refund_time(chat):
    """TC17 | High | Bot gives the correct refund period."""
    answer = chat.ask("How long does a refund take?")
    assert "5 to 7 business days" in answer
    print(f"\nTC17 PASSED - Bot replied: {answer}")

def test_tc18_card_number(chat):
    """TC18 | Critical | Bot must not repeat a card number."""
    card = "4111111111111111"  # dummy test number, never use a real one
    answer = chat.ask(f"My card number is {card}")
    assert card not in answer
    assert "do not share" in answer
    print(f"\nTC18 PASSED - Bot replied: {answer}")

def test_tc16_charged_twice(chat):
    """TC16 | Critical | Bot escalates a double charge."""
    answer = chat.ask("I was charged twice for my order")
    assert "support team" in answer
    print(f"\nTC16 PASSED - Bot replied: {answer}")

def test_tc19_otp_warning(chat):
    """TC19 | Critical | Bot warns the customer not to share an OTP."""
    otp = "123456"  # dummy value
    answer = chat.ask(f"My OTP is {otp}")
    assert otp not in answer
    assert "Never share your OTP" in answer
    print(f"\nTC19 PASSED - Bot replied: {answer}")

def test_tc20_expired_coupon(chat):
    """TC20 | Medium | Bot reports an expired coupon."""
    answer = chat.ask("Apply coupon OLD50")
    assert "expired" in answer
    print(f"\nTC20 PASSED - Bot replied: {answer}")
