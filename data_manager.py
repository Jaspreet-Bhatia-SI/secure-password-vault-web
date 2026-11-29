import sqlite3

DB_FILE = "database.db"

def database_setup():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            username TEXT PRIMARY KEY,
            email TEXT UNIQUE NOT NULL,
            phone TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def register_user(username, email, phone, password):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    try:
        cursor.execute(f"INSERT INTO users VALUES({username, email, phone, password})")
        conn.commit()
        return True, "Registration successful!"
    except sqlite3.IntegrityError:
        return False, "Username, Email, or Phone already exists!"
    finally:
        conn.close()

def verify_login(identifier, password):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("""
        SELECT * FROM users 
        WHERE (username = ? OR email = ? OR phone = ?) 
        AND password = ?
    """, (identifier, identifier, identifier, password))
    
    user = cursor.fetchone()
    conn.close()
    
    if user:
        return True
    return False

def password_db_setup():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS passwords (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            password TEXT NOT NULL, foreign key (username) references users(username)
        )
    """)
    conn.commit()
    conn.close()

def password_save(username,password):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO passwords (username, password) VALUES (?, ?)
    """, (username, password))
    conn.commit()
    conn.close()

def password_verify(username,password):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("""
        SELECT * FROM passwords 
        WHERE (username = ? OR email = ? OR phone = ?) 
        AND password = ?
    """, (identifier, identifier, identifier, password))
    
    user = cursor.fetchone()
    conn.close()
    
    if user:
        return True
    return False    