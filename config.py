# Password strength criteria configuration
PASSWORD_CRITERIA = {
    'min_length': 8,
    'medium_length': 12,
    'strong_length': 16,
    'require_uppercase': True,
    'require_lowercase': True,
    'require_digits': True,
    'require_special': True
}

# Special characters allowed
SPECIAL_CHARACTERS = "!@#$%^&*()_+-=[]{}|;:,.<>?"

# Database configuration
DB_NAME = 'password_history.db'
DB_TABLE = 'password_history'