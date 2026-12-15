def test_unknown_question(chat):
    answer = chat.ask("Who will win the match in 2050?")
    assert "not sure" in answer

def test_spelling_mistake(chat):
    answer = chat.ask("What is the capitl of Indai?")
    assert "New Delhi" in answer