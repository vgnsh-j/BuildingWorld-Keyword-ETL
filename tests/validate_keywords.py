import csv

with open('data/products.csv') as f:
    products = {row['product_name'].lower().strip() for row in csv.DictReader(f)}

print("Real Products:", products)
print("\n--- VALIDATION REPORT ---\n")

correct = 0
incorrect = 0

with open('data/search_keywords.csv') as f:
    for row in csv.DictReader(f):
        keyword = row['keyword'].lower().strip()
        results = int(row['results_found'])
        exists = keyword in products

        if exists and results > 0:
            print(f"✅ CORRECT | {keyword} | Exists + {results} results")
            correct += 1
        elif exists and results == 0:
            print(f"❌ INCORRECT | {keyword} | Exists but 0 results - BUG!")
            incorrect += 1
        elif not exists and results > 0:
            print(f"❌ INCORRECT | {keyword} | NOT Exists but {results} results - BUG!")
            incorrect += 1
        else:
            print(f"✅ CORRECT | {keyword} | Not exists + 0 results")
            correct += 1

print(f"\nTotal: Correct={correct}, Incorrect={incorrect}")