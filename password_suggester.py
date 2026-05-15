import secrets
import string
from config import PASSWORD_CRITERIA, SPECIAL_CHARACTERS

class PasswordSuggester:
    """
    Generates strong password suggestions based on criteria.
    Uses cryptographically secure random generation.
    """
    
    def __init__(self):
        self.uppercase = string.ascii_uppercase
        self.lowercase = string.ascii_lowercase
        self.digits = string.digits
        self.special = SPECIAL_CHARACTERS
    
    def generate_suggestion(self, length=16, include_special=True):
        """
        Generate a strong password suggestion.
        
        Args:
            length: Desired password length
            include_special: Include special characters
        
        Returns: str - Generated password
        """
        # Ensure minimum length
        length = max(length, self.criteria['min_length'])
        
        # Start with at least one character from each category
        password_chars = []
        
        # Add one uppercase letter
        password_chars.append(secrets.choice(self.uppercase))
        
        # Add one lowercase letter
        password_chars.append(secrets.choice(self.lowercase))
        
        # Add one digit
        password_chars.append(secrets.choice(self.digits))
        
        # Add one special character if requested
        if include_special:
            password_chars.append(secrets.choice(self.special))
        
        # Build pool of remaining characters
        char_pool = self.uppercase + self.lowercase + self.digits
        if include_special:
            char_pool += self.special
        
        # Fill remaining length with random characters
        remaining = length - len(password_chars)
        password_chars.extend(
            secrets.choice(char_pool) for _ in range(remaining)
        )
        
        # Shuffle to avoid predictable [UPPER][lower][digit][special] pattern
        password_list = list(password_chars)
        secrets.SystemRandom().shuffle(password_list)
        
        return ''.join(password_list)
    
    def generate_multiple_suggestions(self, count=5, length=16):
        """
        Generate multiple password suggestions.
        
        Args:
            count: Number of suggestions
            length: Password length for each
        
        Returns: list - Generated passwords
        """
        return [self.generate_suggestion(length) for _ in range(count)]
    
    def generate_memorable_password(self):
        """
        Generate a more memorable password using pattern:
        Word + Number + SpecialChar + RandomChars
        """
        words = ['sunset', 'falcon', 'island', 'thunder', 'crystal', 'phoenix']
        
        password = secrets.choice(words).capitalize()
        password += str(secrets.randbelow(10000)).zfill(4)
        password += secrets.choice(self.special)
        password += ''.join(
            secrets.choice(self.uppercase + self.lowercase) 
            for _ in range(4)
        )
        
        return password