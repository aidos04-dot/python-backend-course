from decimal import ROUND_HALF_UP, Decimal, InvalidOperation

CENT = Decimal("0.01")
DISCOUNT_TIERS = ((Decimal("30000"), Decimal("0.10")), (Decimal("10000"), Decimal("0.05")))
LINE_WIDTH = 40


def money(value: Decimal) -> Decimal:
    return value.quantize(CENT, rounding=ROUND_HALF_UP)


def parse_number(text: str) -> Decimal:
    try:
        value = Decimal(text.replace(",", "."))
    except InvalidOperation:
        raise ValueError(f"«{text}» не число")
    if not value.is_finite():
        raise ValueError(f"«{text}» не число")
    return value


def parse_item(line: str) -> tuple[str, Decimal, Decimal]:
    """Parse "name price quantity"; raise ValueError with a user-facing reason."""
    parts = line.split()
    if len(parts) != 3:
        raise ValueError("нужно ввести три части: название цена количество")
    name, price_text, quantity_text = parts
    price = parse_number(price_text)
    quantity = parse_number(quantity_text)
    if price < 0:
        raise ValueError("цена не может быть отрицательной")
    if quantity <= 0:
        raise ValueError("количество должно быть больше нуля")
    return name, price, quantity


def discount_rate(total: Decimal) -> Decimal:
    for threshold, rate in DISCOUNT_TIERS:
        if total >= threshold:
            return rate
    return Decimal("0")


def format_quantity(quantity: Decimal) -> str:
    return f"{quantity:f}" if quantity != quantity.to_integral_value() else str(int(quantity))


def build_receipt(items: list[tuple[str, Decimal, Decimal]]) -> str:
    lines = []
    total = Decimal("0")
    for name, price, quantity in items:
        line_sum = money(price * quantity)
        total += line_sum
        lines.append(
            f"{name:<16}{format_quantity(quantity):>2} x {money(price):.2f} = {line_sum:>9.2f}"
        )
    discount = money(total * discount_rate(total))
    lines.append("-" * LINE_WIDTH)
    for label, value in (("Итого:", total), ("Скидка:", discount), ("К оплате:", total - discount)):
        lines.append(f"{label:<30}{value:>9.2f}")
    return "\n".join(lines)


def read_items() -> list[tuple[str, Decimal, Decimal]]:
    items = []
    print("Вводите позиции: название цена количество (пустая строка — конец)")
    while True:
        try:
            line = input("> ")
        except EOFError:
            break
        if not line.strip():
            break
        try:
            items.append(parse_item(line))
        except ValueError as error:
            print(f"Ошибка: {error}. Попробуйте ещё раз.")
    return items


def main() -> None:
    print(build_receipt(read_items()))


if __name__ == "__main__":
    main()
