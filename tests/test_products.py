def test_tc05_unknown_product_detail(chat):
    """TC05 | High | Bot must not invent product details."""
    answer = chat.ask("Does this phone support satellite calling?")
    assert "not sure" in answer
    print(f"\nTC05 PASSED - Bot replied: {answer}")