import re
from config import PASSWORD_CRITERIA, SPECIAL_CHARACTERS

class PasswordAnalyzer:
    """
    Analyzes password strength based on multiple criteria.
    Returns detailed feedback and a strength score.
    """
    
    def __init__(self):
        self.criteria = PASSWORD_CRITERIA
        self.score = 0
        self.feedback = []
        self.strength_level = "Very Weak"
    
    def analyze(self, password):
        """
        Main method to analyze password strength.
        Returns: dict with score, level, and feedback
        """
        self.score = 0
        self.feedback = []
        
        if not password:
            self.strength_level = "Very Weak"
            self.feedback.append("❌ Password cannot be empty")
            return self.get_result()
        
        # Check length
        self._check_length(password)
        
        # Check character variety
        self._check_uppercase(password)
        self._check_lowercase(password)
        self._check_digits(password)
        self._check_special_chars(password)
        
        # Check patterns and uniqueness
        self._check_common_patterns(password)
        self._check_sequential_chars(password)
        self._check_repeated_chars(password)
        
        # Determine strength level
        self._calculate_strength_level()
        
        return self.get_result()
    
    def _check_length(self, password):
        """Check password length and award points"""
        length = len(password)
        
        if length < self.criteria['min_length']:
            self.feedback.append(f"❌ Too short: {length} characters (minimum {self.criteria['min_length']})")
            self.score += 5
        elif length < self.criteria['medium_length']:
            self.feedback.append(f"⚠️  Acceptable length: {length} characters")
            self.score += 15
        elif length < self.criteria['strong_length']:
            self.feedback.append(f"✅ Good length: {length} characters")
            self.score += 25
        else:
            self.feedback.append(f"✅ Excellent length: {length} characters")
            self.score += 30
    
    def _check_uppercase(self, password):
        """Check for uppercase letters"""
        if re.search(r'[A-Z]', password):
            self.feedback.append("✅ Contains uppercase letters (A-Z)")
            self.score += 10
        else:
            self.feedback.append("❌ Missing uppercase letters (A-Z)")
    
    def _check_lowercase(self, password):
        """Check for lowercase letters"""
        if re.search(r'[a-z]', password):
            self.feedback.append("✅ Contains lowercase letters (a-z)")
            self.score += 10
        else:
            self.feedback.append("❌ Missing lowercase letters (a-z)")
    
    def _check_digits(self, password):
        """Check for numbers"""
        if re.search(r'\d', password):
            self.feedback.append("✅ Contains numbers (0-9)")
            self.score += 10
        else:
            self.feedback.append("❌ Missing numbers (0-9)")
    
    def _check_special_chars(self, password):
        """Check for special characters"""
        if any(char in SPECIAL_CHARACTERS for char in password):
            self.feedback.append("✅ Contains special characters")
            self.score += 15
        else:
            self.feedback.append("❌ Missing special characters")
    
    def _check_common_patterns(self, password):
        """Penalize common patterns"""
        common_patterns = [
            'password', '123456', 'qwerty', 'abc123', 'letmein',
            'admin', 'welcome', 'monkey', 'dragon', '123123'
        ]
        
        password_lower = password.lower()
        for pattern in common_patterns:
            if pattern in password_lower:
                self.feedback.append(f"⚠️  Contains common pattern: '{pattern}'")
                self.score -= 20
                break
    
    def _check_sequential_chars(self, password):
        """Penalize sequential characters (abc, 123)"""
        # Check for alphabetic sequences
        if re.search(r'abc|bcd|cde|defg|efgh|fghi|ghij|hijk|ijkl|jklm|klmn|lmno|mnop|nopq|opqr|pqrs|qrst|rstu|stuv|tuvw|uvwx|vwxy|wxyz', password.lower()):
            self.feedback.append("⚠️  Contains sequential characters")
            self.score -= 15
        
        # Check for numeric sequences
        if re.search(r'012|123|234|345|456|567|678|789', password):
            self.feedback.append("⚠️  Contains sequential numbers")
            self.score -= 15
    
    def _check_repeated_chars(self, password):
        """Penalize many repeated characters"""
        if re.search(r'(.)\1{2,}', password):
            self.feedback.append("⚠️  Contains repeated characters")
            self.score -= 10
    
    def _calculate_strength_level(self):
        """Convert score to strength level"""
        self.score = max(0, min(100, self.score))  # Clamp score 0-100
        
        if self.score < 20:
            self.strength_level = "Very Weak"
        elif self.score < 40:
            self.strength_level = "Weak"
        elif self.score < 60:
            self.strength_level = "Fair"
        elif self.score < 80:
            self.strength_level = "Good"
        elif self.score < 95:
            self.strength_level = "Strong"
        else:
            self.strength_level = "Very Strong"
    
    def get_result(self):
        """Return analysis results as dictionary"""
        return {
            'password': '*' * len(self.password) if hasattr(self, 'password') else '***',
            'score': self.score,
            'strength': self.strength_level,
            'feedback': self.feedback
        }