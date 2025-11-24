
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

if __name__=="__main__":
    #clean
    test_lines = ["Laptop,1000,3", " ", "Phone,500,5", "\n", "Tablet,700,2"]
    print(f" inpit: {test_lines}")
    cleaned = clean_lines(test_lines)
    print(f"   resulta: {cleaned}")
    print()
    #parse
    print("2parse_products:")
    print(f"   input: {cleaned}")
    parsed = parse_products(cleaned)
    print(f"resulta: {parsed}")
    print()
