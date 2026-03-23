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
        cur.execute("CREATE TABLE IF NOT EXISTS category(cid INTEGER PRIMARY KEY AUTOINCREMENT,name text)")
        con.commit()
        con.close()
    
    def test_add_category(self):
        con = sqlite3.connect(self.db_path)
        cur = con.cursor()
        
        cur.execute("insert into category(name) values(?)", ("TestCategory",))
        con.commit()
        
        cur.execute("Select * from category where name=?", ("TestCategory",))
        row = cur.fetchone()
        con.close()
        
        self.assertIsNotNone(row)
        self.assertEqual(row[1], "TestCategory")

if __name__ == '__main__':
    unittest.main()
