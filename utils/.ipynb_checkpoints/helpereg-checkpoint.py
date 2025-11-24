def clean_lines(lines):
    for line in lines:
        stripped = line.strip()
        if stripped:
            yield stripped

def parse_products(lines):
    for line in lines:
        try:
            parts = line.split(',')
            if len(parts) == 3:
                name = parts[0].strip()
                price = float(parts[1].strip())
                quantity = int(parts[2].strip())
                yield (name, price, quantity)
        except (ValueError, IndexError):
            continue

if __name__=="__main__":
    #clean
    test_lines = ["Laptop,1000,3", " ", "Phone,500,5", "\n", "Tablet,700,2"]
    print(f" inpit: {test_lines}")
    cleaned = clean_lines(test_lines)
    print(f"   resulta: {cleaned}")
    print()
    #parse