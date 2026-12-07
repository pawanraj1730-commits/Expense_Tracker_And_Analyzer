from datetime import date

def parse_amount(raw_amount: str) -> float:
    cleaned = raw_amount.strip()

    try:
        value = float(cleaned)
    except ValueError as exc:
        raise ValueError(f"Amount must be a number, got `{raw_amount}`.") from exc

    if value <= 0:
        raise ValueError("Amount 0 se bda hona chahiye")

    return round(value, 2)

def build_expense(
    raw_date: str,
    raw_category: str,
    raw_amount: str,
    raw_note: str = "",
) -> dict:
    """Validate inputs and return a clean expense dictionary."""
    clean_date = parse_date(raw_date)

    clean_category = raw_category.strip().lower()
    if not clean_category:
        raise ValueError("Category must not be empty.")

    clean_amount = parse_amount(raw_amount)
    clean_note = raw_note.strip()

    return {
        "date": clean_date,
        "category": clean_category,
        "amount": clean_amount,
        "note": clean_note,
    }