from password_analyzer import PasswordAnalyzer
from password_suggester import PasswordSuggester
from database_manager import PasswordHistoryManager

class PasswordStrengthTool:
    """Main application interface for password analysis"""
    
    def __init__(self):
        self.analyzer = PasswordAnalyzer()
        self.suggester = PasswordSuggester()
        self.db_manager = PasswordHistoryManager()
    
    def print_header(self):
        """Print application header"""
        print("\n" + "="*60)
        print("    PASSWORD STRENGTH ANALYZER")
        print("    Internship Project Assignment")
        print("="*60 + "\n")
    
    def print_menu(self):
        """Display main menu"""
        print("\n┌─ MAIN MENU ─────────────────────────────────┐")
        print("│ 1. Analyze Password Strength")
        print("│ 2. Generate Strong Password")
        print("│ 3. Check Password Reuse History")
        print("│ 4. View Tips & Best Practices")
        print("│ 5. Exit")
        print("└─────────────────────────────────────────────┘")
    
    def analyze_password(self):
        """Analyze a user-provided password"""
        print("\n--- Password Analysis ---")
        password = input("Enter password to analyze (won't be stored): ")
        
        result = self.analyzer.analyze(password)
        
        print("\n" + "="*60)
        print(f"STRENGTH LEVEL: {result['strength']}")
        print(f"SCORE: {result['score']}/100")
        print("="*60)
        print("\nFEEDBACK:")
        for feedback in result['feedback']:
            print(f"  {feedback}")
        print()
    
    def generate_password(self):
        """Generate strong password suggestions"""
        print("\n--- Generate Strong Password ---")
        
        print("\n1. Standard Strong Password (16 chars)")
        print("2. Custom Length")
        print("3. Memorable Password")
        print("4. Multiple Suggestions (5 passwords)")
        
        choice = input("\nSelect option (1-4): ").strip()
        
        if choice == '1':
            pwd = self.suggester.generate_suggestion()
            self._display_generated_password(pwd)
        
        elif choice == '2':
            try:
                length = int(input("Enter desired length (8-32): "))
                if 8 <= length <= 32:
                    pwd = self.suggester.generate_suggestion(length)
                    self._display_generated_password(pwd)
                else:
                    print("❌ Length must be between 8-32")
            except ValueError:
                print("❌ Invalid input")
        
        elif choice == '3':
            pwd = self.suggester.generate_memorable_password()
            self._display_generated_password(pwd)
        
        elif choice == '4':
            pwds = self.suggester.generate_multiple_suggestions()
            print("\n✅ Suggested Passwords:")
            for i, pwd in enumerate(pwds, 1):
                print(f"  {i}. {pwd}")
        
        else:
            print("❌ Invalid option")
    
    def _display_generated_password(self, password):
        """Display and verify generated password"""
        print(f"\n✅ Generated Password: {password}")
        
        # Analyze the generated password to show it's strong
        result = self.analyzer.analyze(password)
        print(f"\nStrength Analysis:")
        print(f"  Score: {result['score']}/100")
        print(f"  Level: {result['strength']}")
    
    def check_reuse(self):
        """Check if password was previously used"""
        print("\n--- Password Reuse Check ---")
        username = input("Enter username: ").strip()
        password = input("Enter password to check: ")
        
        is_reused = self.db_manager.check_password_reuse(username, password)
        
        if is_reused:
            print("\n⚠️  WARNING: This password was used before!")
            print("    Please choose a different password.")
        else:
            print("\n✅ This is a new password for this user.")
            
            save = input("Save to history? (y/n): ").strip().lower()
            if save == 'y':
                success, msg = self.db_manager.add_password(username, password)
                print(f"  {msg}")
        
        # Show password strength
        result = self.analyzer.analyze(password)
        print(f"\nPassword Strength: {result['strength']} ({result['score']}/100)")
    
    def show_tips(self):
        """Display password security tips"""
        print("\n" + "="*60)
        print("PASSWORD SECURITY BEST PRACTICES")
        print("="*60)
        
        tips = [
            ("Length", "Use at least 12-16 characters; longer is better"),
            ("Complexity", "Mix uppercase, lowercase, numbers, and symbols"),
            ("Uniqueness", "Never reuse passwords across accounts"),
            ("Dictionary", "Avoid common words, names, or patterns"),
            ("Personal", "Don't use birthdates, phone numbers, or names"),
            ("Manager", "Use a password manager for secure storage"),
            ("Update", "Change passwords if compromised"),
            ("Two-Factor", "Enable 2FA when available for extra security"),
            ("Storage", "NEVER share passwords via email/chat"),
            ("Backup", "Keep recovery codes in secure location"),
        ]
        
        for i, (category, tip) in enumerate(tips, 1):
            print(f"\n{i}. {category.upper()}")
            print(f"   → {tip}")
        
        print("\n" + "="*60 + "\n")
    
    def run(self):
        """Main application loop"""
        self.print_header()
        
        while True:
            self.print_menu()
            choice = input("Select option (1-5): ").strip()
            
            if choice == '1':
                self.analyze_password()
            elif choice == '2':
                self.generate_password()
            elif choice == '3':
                self.check_reuse()
            elif choice == '4':
                self.show_tips()
            elif choice == '5':
                print("\n👋 Thank you for using Password Strength Analyzer!")
                print("   Stay secure!\n")
                break
            else:
                print("\n❌ Invalid option. Please try again.")


if __name__ == "__main__":
    tool = PasswordStrengthTool()
    tool.run()