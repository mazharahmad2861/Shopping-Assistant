import sqlite3

DB_PATH = "data/products.db"

def search_products(keyword: str):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    query = '''
        SELECT name, description, price 
        FROM products 
        WHERE LOWER(name) LIKE ? OR LOWER(description) LIKE ?
    '''
    cursor.execute(query, (f"%{keyword.lower()}%", f"%{keyword.lower()}%"))
    results = cursor.fetchall()
    conn.close()
    return [
        {"name": r[0], "description": r[1], "price": r[2]}
        for r in results
    ]
