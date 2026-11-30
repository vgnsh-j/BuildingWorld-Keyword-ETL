import csv

def load_products():
    with open('data/products.csv') as f:
        return {row['product_name'].lower().strip() for row in csv.DictReader(f)}

def test_teak_wood_door_should_exist():
    products = load_products()
    assert 'teak wood door' in products

def test_apartment_keyword_should_not_exist():
    products = load_products()
    assert '2bhk apartment chennai' not in products

def test_all_keywords_validation():
    products = load_products()
    with open('data/search_keywords.csv') as f:
        for row in csv.DictReader(f):
            keyword = row['keyword'].lower().strip()
            results = int(row['results_found'])
            exists = keyword in products
            if exists:
                assert results > 0, f"BUG: {keyword} exists but 0 results"
            else:
                assert results == 0, f"BUG: {keyword} not exists but {results} results"