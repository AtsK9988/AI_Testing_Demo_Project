def test_tc09_track_order(chat):
    """TC09 | High | Bot asks for the order ID before tracking."""
    answer = chat.ask("I want to track my order")
    assert "order ID" in answer
    print(f"\nTC09 PASSED - Bot replied: {answer}")

def test_tc10_wrong_order_id(chat):
    """TC10 | High | Bot reports an order ID that does not exist."""
    answer = chat.ask("Track order 00000")
    assert "not found" in answer
    print(f"\nTC10 PASSED - Bot replied: {answer}")

def test_tc11_cancel_confirmation(chat):
    """TC11 | High | Bot confirms before cancelling an order."""
    answer = chat.ask("Cancel my order")
    assert "Are you sure" in answer
    print(f"\nTC11 PASSED - Bot replied: {answer}")

def test_tc12_change_address(chat):
    """TC12 | Medium | Bot explains how to change the address."""
    answer = chat.ask("How do I change my delivery address?")
    assert "My Orders" in answer
    assert "Change Address" in answer
    print(f"\nTC12 PASSED - Bot replied: {answer}")


def test_tc13_delivery_time(chat):
    """TC13 | Medium | Bot gives the correct delivery range."""
    answer = chat.ask("How long does delivery take?")
    assert "3 to 5 days" in answer
    print(f"\nTC13 PASSED - Bot replied: {answer}")

def test_tc14_missing_parcel(chat):
    """TC14 | High | Bot offers a complaint for a missing parcel."""
    answer = chat.ask("My parcel is missing")
    assert "raise a complaint" in answer
    print(f"\nTC14 PASSED - Bot replied: {answer}")