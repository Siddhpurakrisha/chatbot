"""
Complete setup script for CampusMate with XAMPP
This will set up everything automatically
"""

import pymysql
from werkzeug.security import generate_password_hash

def setup_database():
    """Setup database and fix passwords"""
    print("🔧 Setting up CampusMate database...")
    
    try:
        # Connect to MySQL
        connection = pymysql.connect(
            host='localhost',
            user='root',
            password='',
            database='campusmate',
            port=3306
        )
        
        cursor = connection.cursor()
        
        print("📝 Hashing passwords for all students...")
        
        # Check if users exist
        cursor.execute("SELECT COUNT(*) FROM users")
        user_count = cursor.fetchone()[0]
        
        if user_count == 0:
            print("❌ No users found. Please import database.sql first!")
            return False
        
        # Get all users with plain text passwords (enrollment numbers)
        cursor.execute("SELECT id, email FROM users WHERE password NOT LIKE 'pbkdf2:sha256:%'")
        users = cursor.fetchall()
        
        if not users:
            print("✅ All passwords are already hashed!")
            return True
        
        print(f"🔐 Found {len(users)} users with plain passwords. Hashing...")
        
        # Hash each user's password
        for user_id, email in users:
            # Check if admin user
            if email == 'admin@campusmate.com':
                password = 'admin123'
            else:
                # Extract enrollment number from email (e.g., 2302106001@campusmate.com -> 2302106001)
                password = email.split('@')[0]
            
            hashed_password = generate_password_hash(password)
            
            cursor.execute(
                "UPDATE users SET password = %s WHERE id = %s",
                (hashed_password, user_id)
            )
        
        connection.commit()
        
        print("✅ Database setup complete!")
        print("\n🔐 Login Credentials:")
        print("━" * 50)
        print("👨‍💼 Admin Login:")
        print("   Email: admin@campusmate.com")
        print("   Password: admin123")
        print("\n👨‍🎓 Student Login:")
        print("   Email: [enrollment]@campusmate.com")
        print("   Password: [enrollment number]")
        print("\n   Example:")
        print("   Email: 2302106001@campusmate.com")
        print("   Password: 2302106001")
        print("━" * 50)
        
        # Show database stats
        cursor.execute("SELECT COUNT(*) FROM users")
        users = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM events")
        events = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM faq")
        faqs = cursor.fetchone()[0]
        
        print(f"\n📊 Database Statistics:")
        print(f"   Users: {users}")
        print(f"   Events: {events}")
        print(f"   FAQs: {faqs}")
        
        connection.close()
        return True
        
    except pymysql.err.OperationalError as e:
        print(f"❌ Cannot connect to MySQL: {e}")
        print("\n🔧 Troubleshooting:")
        print("1. Make sure XAMPP MySQL is running")
        print("2. Check XAMPP Control Panel - MySQL should be green")
        return False
        
    except pymysql.err.ProgrammingError as e:
        print(f"❌ Database error: {e}")
        print("\n📋 Setup Instructions:")
        print("1. Open phpMyAdmin (http://localhost/phpmyadmin)")
        print("2. Create database named 'campusmate'")
        print("3. Import database.sql file")
        print("4. Run this script again")
        return False
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def main():
    print("🎓 CampusMate Complete Setup")
    print("=" * 50)
    
    if setup_database():
        print("\n🚀 Setup Complete! You can now:")
        print("1. Run: python app.py")
        print("2. Visit: http://localhost:5000")
        print("3. Login with credentials above")
        print("\n✨ Enjoy CampusMate!")
    else:
        print("\n❌ Setup failed. Please check the errors above.")

if __name__ == "__main__":
    main()
