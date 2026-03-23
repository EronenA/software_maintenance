import unittest
import sqlite3
import os
import tempfile
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

class TestCategoryDatabase(unittest.TestCase):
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
        cur.execute("CREATE TABLE IF NOT EXISTS supplier(invoice INTEGER PRIMARY KEY AUTOINCREMENT,name text,contact text,desc text)")
        con.commit()
        con.close()
    
    def test_add_supplier(self):
        con = sqlite3.connect(self.db_path)
        cur = con.cursor()
        
        cur.execute("insert into supplier(name, contact, desc) values(?, ?, ?)", ("Test Supplier", "123456", "Test Description"))
        con.commit()
        
        cur.execute("Select * from supplier where name=?", ("Test Supplier",))
        row = cur.fetchone()
        con.close()
        
        self.assertIsNotNone(row)
        self.assertEqual(row[1], "Test Supplier")

if __name__ == '__main__':
    unittest.main()
