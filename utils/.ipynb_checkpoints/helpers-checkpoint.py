
def clean_lines(lines):
    cleaned = []
    for line in lines:
        stripped = line.strip()
        if stripped:
            cleaned.append(stripped)
    return cleaned

def parse_products(lines):
    products = []
    for line in lines:
        try:
            parts = line.split(',')
            if len(parts) == 3:
                name = parts[0].strip()
                price = float(parts[1].strip())
                quantity = int(parts[2].strip())
                products.append((name, price, quantity))
        except (ValueError, IndexError):
            continue
    return products
