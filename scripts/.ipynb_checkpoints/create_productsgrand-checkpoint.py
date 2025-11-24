import os
import sys

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from utils.helpers import clean_lines, parse_products
from utils.product import Product

def main():
    try:
        file_path = os.path.join('data', 'raw', 'data.txt')
        
        with open(file_path, 'r', encoding='utf-8') as file:
            lines = file.readlines()
        
        cleaned_lines = list(clean_lines(lines))
        parsed_products = list(parse_products(cleaned_lines))
        
        total_sales = 0
        
        for name, price, quantity in parsed_products:
            product = Product(name, price, quantity)
            product_total = product.total_value()
            total_sales += product_total
            print(f"{product.name}: {product_total}")
        
        print(f"\nVentes Totales: {total_sales}")
        
    except FileNotFoundError:
        print("Erreur: Fichier data/raw/data.txt non trouvé")
    except Exception as e:
        print(f"Erreur: {e}")

if __name__ == "__main__":
    main()