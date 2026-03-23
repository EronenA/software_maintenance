import unittest
import sqlite3
import tempfile
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

class TestIntegration(unittest.TestCase):
    def setUp(self):
        # Create a temporary database for testing
        self.test_db = tempfile.NamedTemporaryFile(delete=False, suffix='.db')
        self.test_db.close()
        self.db_path = self.test_db.name
        self.setup_test_database()
    
    def tearDown(self):
        # Clean up test database
        if os.path.exists(self.db_path):
            os.remove(self.db_path)
    
    def setup_test_database(self):
        # Create test database schema
        con = sqlite3.connect(self.db_path)
        cur = con.cursor()
        
        cur.execute("CREATE TABLE IF NOT EXISTS category(cid INTEGER PRIMARY KEY AUTOINCREMENT,name text)")
        cur.execute("CREATE TABLE IF NOT EXISTS supplier(invoice INTEGER PRIMARY KEY AUTOINCREMENT,name text,contact text,desc text)")
        cur.execute("CREATE TABLE IF NOT EXISTS product(pid INTEGER PRIMARY KEY AUTOINCREMENT, Category text, Supplier text, name text, price text, qty text, status text)")
        
        con.commit()
        con.close()
    
    def test_create_product_with_category(self):
        con = sqlite3.connect(self.db_path)
        cur = con.cursor()
        
        cur.execute("insert into category(name) values(?)", ("TestCategory",))
        con.commit()
        
        cur.execute("Select * from category where name=?", ("TestCategory",))
        category_name = cur.fetchone()[1]
        
        cur.execute("insert into product(Category, Supplier, name, price, qty, status) values(?,?,?,?,?,?)", (category_name, "TestSupplier", "Laptop", "999", "10", "Active"))
        con.commit()
        
        cur.execute("Select * from product where Category=?", (category_name,))
        product = cur.fetchone()
        con.close()
        
        self.assertIsNotNone(product)
        self.assertEqual(product[3], "Laptop")

    def test_create_product_with_supplier(self):
        con = sqlite3.connect(self.db_path)
        cur = con.cursor()
        
        cur.execute("insert into supplier(name, contact, desc) values(?, ?, ?)", ("Supplier A", "1234", "Test Description"))
        con.commit()
        
        cur.execute("Select * from supplier where name=?", ("Supplier A",))
        supplier_name = cur.fetchone()[1]
        
        cur.execute("insert into product(Category, Supplier, name, price, qty, status) values(?,?,?,?,?,?)", ("TestCategory", supplier_name, "Phone", "499", "20", "Active"))
        con.commit()
        
        cur.execute("Select * from product where Supplier=?", (supplier_name,))
        product = cur.fetchone()
        con.close()
        
        self.assertIsNotNone(product)
        self.assertEqual(product[3], "Phone")

if __name__ == '__main__':
    unittest.main()
