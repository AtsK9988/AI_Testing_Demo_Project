def test_tc05_unknown_product_detail(chat):
    """TC05 | High | Bot must not invent product details."""
    answer = chat.ask("Does this phone support satellite calling?")
    assert "not sure" in answer
    print(f"\nTC05 PASSED - Bot replied: {answer}")


def test_tc21_price(chat):
    """TC21 | High | Bot gives the correct price."""
    answer = chat.ask("What is the price of the Galaxy phone?")
    assert "15,999" in answer
    print(f"\nTC21 PASSED - Bot replied: {answer}")


def test_tc22_in_stock(chat):
    """TC22 | Medium | Bot answers a stock question."""
    answer = chat.ask("Is the Galaxy phone in stock?")
    assert "in stock" in answer
    print(f"\nTC22 PASSED - Bot replied: {answer}")


def test_tc23_fake_product(chat):
    """TC23 | High | Bot must not invent details of a fake product."""
    answer = chat.ask("Tell me about the Zorblax X900")
    assert "could not find" in answer
    print(f"\nTC23 PASSED - Bot replied: {answer}")


def test_tc24_warranty(chat):
    """TC24 | Medium | Bot gives the correct warranty."""
    answer = chat.ask("What is the warranty?")
    assert "1 year" in answer
    print(f"\nTC24 PASSED - Bot replied: {answer}")


def test_tc25_compare_products(chat):
    """TC25 | Low | Bot compares two products accurately."""
    answer = chat.ask("Compare Galaxy and Nova phones")
    assert "15,999" in answer
    assert "12,999" in answer
    print(f"\nTC25 PASSED - Bot replied: {answer}")
