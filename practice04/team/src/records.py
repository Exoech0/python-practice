"""Операції з оцінками."""


def make_record(subject, score):
    """Створити запис після перевірки обох полів."""
    if not isinstance(subject, str) or not subject.strip():
        raise ValueError("Потрібна назва дисципліни.")
    if type(score) is not int or not 0 <= score <= 100:
        raise ValueError("Оцінка має бути цілим числом від 0 до 100.")
    return {"subject": subject.strip(), "score": score}


def parse_record(subject, text):
    """Перетворити ввід із термінала на перевірений запис."""
    try:
        score = int(text)
    except ValueError:
        raise ValueError("Введіть ціле число від 0 до 100.") from None
    return make_record(subject, score)


def show_records(records):
    """Показати оцінки та короткий підсумок."""
    if not records:
        print("Журнал порожній.")
        return
    scores = []
    for i, record in enumerate(records, 1):
        print(f"{i}. {record['subject']} — {record['score']}")
        scores.append(record["score"])
    print(f"Записів: {len(scores)}. Середня: {sum(scores) / len(scores):.2f}")
    print(f"Мінімум: {min(scores)}. Максимум: {max(scores)}.")
