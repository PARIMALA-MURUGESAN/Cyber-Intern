import sqlite3
import hashlib
from datetime import datetime
from config import DB_NAME, DB_TABLE

class PasswordHistoryManager:
    """
    Manages password history database to prevent reuse.
    Uses cryptographic hashing for security.
    """
    
    def __init__(self):
        self.db_name = DB_NAME
        self.table_name = DB_TABLE
        self._create_table()
    
    def _create_table(self):
        """Create password history table if it doesn't exist"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        cursor.execute(f'''
            CREATE TABLE IF NOT EXISTS {self.table_name} (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL,
                password_hash TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def _hash_password(self, password):
        """
        Hash password using SHA-256 for storage.
        Note: In production, use bcrypt, scrypt, or Argon2
        """
        return hashlib.sha256(password.encode()).hexdigest()
    
    def add_password(self, username, password):
        """Store password hash in history"""
        password_hash = self._hash_password(password)
        
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        try:
            cursor.execute(f'''
                INSERT INTO {self.table_name} (username, password_hash)
                VALUES (?, ?)
            ''', (username, password_hash))
            
            conn.commit()
            return True, "Password recorded in history"
        
        except Exception as e:
            return False, f"Error: {str(e)}"
        
        finally:
            conn.close()
    
    def check_password_reuse(self, username, password):
        """
        Check if password was previously used by user.
        
        Returns: bool - True if password already used, False if new
        """
        password_hash = self._hash_password(password)
        
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        try:
            cursor.execute(f'''
                SELECT * FROM {self.table_name}
                WHERE username = ? AND password_hash = ?
            ''', (username, password_hash))
            
            result = cursor.fetchone()
            return result is not None
        
        finally:
            conn.close()
    
    def get_password_history(self, username, limit=10):
        """Retrieve password history for a user"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        try:
            cursor.execute(f'''
                SELECT created_at FROM {self.table_name}
                WHERE username = ?
                ORDER BY created_at DESC
                LIMIT ?
            ''', (username, limit))
            
            results = cursor.fetchall()
            return results
        
        finally:
            conn.close()
    
    def clear_history(self, username):
        """Clear password history for a user"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        try:
            cursor.execute(f'''
                DELETE FROM {self.table_name}
                WHERE username = ?
            ''', (username,))
            
            conn.commit()
            return True, "History cleared"
        
        finally:
            conn.close()