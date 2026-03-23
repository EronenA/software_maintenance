import unittest
import sqlite3
import tempfile
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

class TestEmployeeDatabase(unittest.TestCase):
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
        # Create test database schema for employee
        con = sqlite3.connect(self.db_path)
        cur = con.cursor()
        cur.execute("CREATE TABLE IF NOT EXISTS employee( eid INTEGER PRIMARY KEY AUTOINCREMENT, name text, email text, gender text, contact text, dob text, doj text, pass text, utype text, address text, salary text)")
        con.commit()
        con.close()
    
    def test_add_employee(self):
        con = sqlite3.connect(self.db_path)
        cur = con.cursor()
        
        employee_data = ("John Test", "john@gmail.com", "Male", "123123123", "2000-01-01", "2026-01-01", "password", "Admin", "Address 111", "98765")
        
        cur.execute("insert into employee(name, email, gender, contact, dob, doj, pass, utype, address, salary) values(?,?,?,?,?,?,?,?,?,?)", employee_data)
        con.commit()
        
        cur.execute("Select * from employee where email=?", ("john@gmail.com",))
        row = cur.fetchone()
        con.close()
        
        self.assertIsNotNone(row)
        self.assertEqual(row[1], "John Test")

if __name__ == '__main__':
    unittest.main()
