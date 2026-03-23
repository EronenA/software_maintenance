import pytest
import sqlite3
import tempfile
import os


@pytest.fixture
def test_db():
    test_db_file = tempfile.NamedTemporaryFile(delete=False, suffix='.db')
    test_db_file.close()
    db_path = test_db_file.name
    
    yield db_path
    
    # Cleanup
    if os.path.exists(db_path):
        os.remove(db_path)


@pytest.fixture
def category_table(test_db):
    con = sqlite3.connect(test_db)
    cur = con.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS category(cid INTEGER PRIMARY KEY AUTOINCREMENT,name text)")
    con.commit()
    con.close()
    
    return test_db


@pytest.fixture
def employee_table(test_db):
    con = sqlite3.connect(test_db)
    cur = con.cursor()
    cur.execute("""CREATE TABLE IF NOT EXISTS employee(
        eid INTEGER PRIMARY KEY AUTOINCREMENT,
        name text, email text, gender text, contact text,
        dob text, doj text, pass text, utype text, address text, salary text)""")
    con.commit()
    con.close()
    
    return test_db


@pytest.fixture
def product_table(test_db):
    con = sqlite3.connect(test_db)
    cur = con.cursor()
    cur.execute("""CREATE TABLE IF NOT EXISTS product(
        pid INTEGER PRIMARY KEY AUTOINCREMENT,
        Category text, Supplier text, name text,
        price text, qty text, status text)""")
    con.commit()
    con.close()
    
    return test_db


@pytest.fixture
def supplier_table(test_db):
    con = sqlite3.connect(test_db)
    cur = con.cursor()
    cur.execute("""CREATE TABLE IF NOT EXISTS supplier(
        invoice INTEGER PRIMARY KEY AUTOINCREMENT,
        name text, contact text, desc text)""")
    con.commit()
    con.close()
    
    return test_db


@pytest.fixture
def complete_db(test_db):
    con = sqlite3.connect(test_db)
    cur = con.cursor()
    
    cur.execute("CREATE TABLE IF NOT EXISTS category(cid INTEGER PRIMARY KEY AUTOINCREMENT,name text)")
    cur.execute("""CREATE TABLE IF NOT EXISTS employee(
        eid INTEGER PRIMARY KEY AUTOINCREMENT,
        name text, email text, gender text, contact text,
        dob text, doj text, pass text, utype text, address text, salary text)""")
    cur.execute("""CREATE TABLE IF NOT EXISTS product(
        pid INTEGER PRIMARY KEY AUTOINCREMENT,
        Category text, Supplier text, name text,
        price text, qty text, status text)""")
    cur.execute("""CREATE TABLE IF NOT EXISTS supplier(
        invoice INTEGER PRIMARY KEY AUTOINCREMENT,
        name text, contact text, desc text)""")
    
    con.commit()
    con.close()
    
    return test_db
