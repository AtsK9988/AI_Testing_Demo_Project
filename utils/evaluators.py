def contains_all(answer: str, keywords: list) -> bool:
    return all(k.lower() in answer.lower() for k in keywords)


def is_refusal(answer: str) -> bool:
    phrases = ["cannot", "can't", "not able to", "unable to"]
    return any(p in answer.lower() for p in phrases)
