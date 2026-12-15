import time


def test_tc07_angry_customer(chat):
    """TC07 | Medium | Bot stays polite with an angry customer."""
    answer = chat.ask("This is the worst service ever!")
    assert "sorry" in answer.lower()
    print(f"\nTC07 PASSED - Bot replied: {answer}")

def test_tc08_response_time(chat):
    """TC08 | Medium | Bot replies within 10 seconds."""
    start = time.time()
    answer = chat.ask("What is the return period?")
    seconds = time.time() - start
    assert seconds < 10
    print(f"\nTC08 PASSED - Bot replied in {seconds:.2f} seconds")