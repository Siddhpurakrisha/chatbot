"""
CampusMate - AI-Powered College Assistant Chatbot
Flask Backend Application
"""

from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from flask_mysqldb import MySQL
from werkzeug.security import generate_password_hash, check_password_hash
import openai
import os
from datetime import datetime, timedelta
import random

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-this'  # Change this in production

# MySQL Configuration
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = ''  # Set your MySQL password
app.config['MYSQL_DB'] = 'campusmate'

mysql = MySQL(app)

# OpenAI Configuration (Optional - set your API key)
openai.api_key = os.getenv('OPENAI_API_KEY', '')  # Set via environment variable

# Inspirational quotes for students
QUOTES = [
    "Education is the passport to the future. - Malcolm X",
    "The expert in anything was once a beginner. - Helen Hayes",
    "Success is not final, failure is not fatal. - Winston Churchill",
    "Believe you can and you're halfway there. - Theodore Roosevelt",
    "The only way to do great work is to love what you do. - Steve Jobs"
]

# Mood detection keywords
MOOD_KEYWORDS = {
    'stressed': ['stressed', 'anxiety', 'worried', 'overwhelmed', 'pressure'],
    'happy': ['happy', 'excited', 'great', 'awesome', 'wonderful'],
    'sad': ['sad', 'depressed', 'down', 'upset', 'unhappy'],
    'confused': ['confused', 'lost', 'don\'t understand', 'help', 'stuck']
}

def detect_mood(message):
    """Detect user mood from message"""
    message_lower = message.lower()
    for mood, keywords in MOOD_KEYWORDS.items():
        if any(keyword in message_lower for keyword in keywords):
            return mood
    return 'neutral'

def get_empathetic_response(mood):
    """Get empathetic response based on mood"""
    responses = {
        'stressed': "I understand you're feeling stressed. Remember, it's okay to take breaks. You've got this! 💪",
        'happy': "That's wonderful to hear! Keep that positive energy going! 🌟",
        'sad': "I'm sorry you're feeling down. Remember, tough times don't last, but tough people do. 💙",
        'confused': "Don't worry, confusion is part of learning. Let me help you figure this out! 🤔"
    }
    return responses.get(mood, '')

def get_ai_response(message, user_id=None):
    """Get AI response using OpenAI or fallback to rule-based"""
    mood = detect_mood(message)
    empathy = get_empathetic_response(mood)
    
    # Rule-based responses for common queries with natural language
    message_lower = message.lower()
    
    # Greetings
    if any(word in message_lower for word in ['hello', 'hi', 'hey', 'good morning', 'good afternoon', 'good evening']):
        greetings = [
            "Hey there! 👋 I'm CampusMate, your friendly college assistant. What can I help you with today?",
            "Hi! 😊 Great to see you! I'm here to help with anything college-related. What's on your mind?",
            "Hello! 🎓 Ready to help you out! Whether it's classes, events, or just a quick question - I've got you covered!",
            "Hey! 🌟 CampusMate here! How can I make your college life easier today?"
        ]
        return random.choice(greetings)
    
    # Subjects query
    elif any(word in message_lower for word in ['my subject', 'what subject', 'which subject', 'subjects list', 'enrolled subject']):
        responses = [
            f"{empathy}\n\n� **Your Suabjects - IMSC-CA&IT (Semester 5)**\n\n1️⃣ **Advanced Java**\n   Type: Practical | Lab: 3rd Floor\n\n2️⃣ **Data Communication and Networking**\n   Type: Theory | Classroom: 7th Floor\n\n3️⃣ **PHP with MySQL**\n   Type: Practical | Lab: 3rd Floor\n\n4️⃣ **Implementation of Website Framework II**\n   Type: Project-based\n\n5️⃣ **Software Engineering**\n   Type: Theory | Classroom: 7th Floor\n\nTotal: 5 subjects this semester! 🎓",
            f"{empathy}\n\n🎓 **Semester 5 Subjects**\n\n**Practical Subjects:**\n• Advanced Java\n• PHP with MySQL\n• Implementation of Website Framework II\n\n**Theory Subjects:**\n• Data Communication and Networking\n• Software Engineering\n\nAll subjects are part of IMSC-CA&IT curriculum! 📖",
            f"{empathy}\n\n📖 **Your Course Subjects**\n\nYou're enrolled in these 5 subjects:\n\n✓ Advanced Java\n✓ Data Communication and Networking\n✓ PHP with MySQL\n✓ Implementation of Website Framework II\n✓ Software Engineering\n\nDepartment: IMSC-CA&IT | Semester: 5 🎯"
        ]
        return random.choice(responses)
    
    # Timetable queries
    elif any(word in message_lower for word in ['timetable', 'schedule', 'class', 'today', 'tomorrow']):
        responses = [
            f"{empathy}\n\n📅 **Your Class Schedule (IMSC-CA&IT - Semester 5)**\n\n**Today's Classes:**\n\n• **Advanced Java** - 9:00 AM (Lab - 3rd Floor)\n• **Data Communication and Networking** - 11:00 AM (Classroom - 7th Floor)\n• **PHP with MySQL** - 2:00 PM (Lab - 3rd Floor)\n• **Software Engineering** - 4:00 PM (Classroom - 7th Floor)\n\nDon't forget to bring your practical files for lab sessions! 📚",
            f"{empathy}\n\n📚 **Class Timetable**\n\n**Your schedule for today:**\n\n→ 9:00 AM - Advanced Java (Lab - 3rd Floor)\n→ 11:00 AM - Data Communication and Networking (7th Floor)\n→ 2:00 PM - PHP with MySQL (Lab - 3rd Floor)\n→ 4:00 PM - Software Engineering (7th Floor)\n\nYou have a break after networking class. Perfect time for lunch! 🍽️",
            f"{empathy}\n\n🎓 **Today's Classes - IMSC-CA&IT**\n\n📖 **Morning Session:**\n• Advanced Java - 9:00 AM (3rd Floor Lab)\n• DCN - 11:00 AM (7th Floor Classroom)\n\n💻 **Afternoon Session:**\n• PHP with MySQL - 2:00 PM (3rd Floor Lab)\n• Software Engineering - 4:00 PM (7th Floor Classroom)\n\nStay focused and make the most of your classes! 💪"
        ]
        return random.choice(responses)
    
    # Events queries
    elif any(word in message_lower for word in ['event', 'fest', 'function', 'happening', 'activity']):
        responses = [
            f"{empathy}\n\nOh, you're in for a treat! 🎉 Here's what's coming up:\n\n🎪 **Tech Fest 2026** - Dec 15th, 2026\nThe biggest tech event of the year! Hackathons, coding competitions, and amazing prizes!\n\n🎭 **Cultural Night** - Dec 20th, 2026\nMusic, dance, drama - it's going to be epic!\n\n⚽ **Sports Day** - Jan 5th, 2026\nTime to show off those athletic skills!\n\nWhich one interests you the most?",
            f"{empathy}\n\nGreat question! The campus is buzzing with activities! ✨\n\n• **Tech Fest 2026** - Dec 15th - perfect if you love coding!\n• **Cultural Night** - Dec 20th - bring out your creative side!\n• **Sports Day** - Jan 5th, 2026 - get ready to compete!\n\nWant more details about any of these?",
            f"{empathy}\n\n🎊 **Upcoming College Events 2026**\n\n📅 **December 2026:**\n• Tech Fest - 15th Dec\n• Cultural Night - 20th Dec\n\n📅 **January 2026:**\n• Sports Day - 5th Jan\n\nMark your calendars! Don't miss out! 🎯"
        ]
        return random.choice(responses)
    
    # Faculty queries
    elif any(word in message_lower for word in ['faculty', 'professor', 'teacher', 'contact', 'email']):
        responses = [
            f"{empathy}\n\nLooking to reach out to a professor? 👨‍🏫\n\nYou can find all faculty contact info in the Faculty Directory section. Just let me know which department or professor you need, and I'll help you find their details!\n\nNeed a specific professor's email or office hours?",
            f"{empathy}\n\nI can help you with that! 📧\n\nAll faculty contact information is available in our directory. Which professor are you trying to reach? I can get you their:\n• Email address\n• Office hours\n• Office location\n• Phone extension"
        ]
        return random.choice(responses)
    
    # Attendance queries
    elif any(word in message_lower for word in ['attendance', 'present', 'absent']):
        try:
            if user_id:
                cur = mysql.connection.cursor()
                
                # Get student info with attendance
                cur.execute("""
                    SELECT u.username, s.roll_number, s.department, s.semester, s.attendance_percentage 
                    FROM users u 
                    LEFT JOIN student_info s ON u.id = s.user_id 
                    WHERE u.id = %s
                """, (user_id,))
                student = cur.fetchone()
                cur.close()
                
                if student:
                    name = student[0]
                    roll_no = student[1] if student[1] else 'N/A'
                    department = student[2] if student[2] else 'N/A'
                    semester = student[3] if student[3] else 'N/A'
                    attendance = student[4] if student[4] else 0.0
                    
                    required = 75.0
                    buffer = attendance - required
                    
                    response = f"{empathy}\n\n📊 **Attendance Report**\n\n"
                    response += f"👤 **Name:** {name}\n"
                    response += f"🎓 **Enrollment:** {roll_no}\n"
                    response += f"🏫 **Department:** {department}\n"
                    response += f"📚 **Semester:** {semester}\n\n"
                    response += f"📈 **Current Attendance:** {attendance:.2f}%\n"
                    response += f"⚠️ **Required Minimum:** {required}%\n"
                    response += f"{'✅' if attendance >= required else '❌'} **Buffer:** {buffer:+.2f}%\n\n"
                    
                    if attendance >= 90:
                        response += "🌟 Excellent attendance! Keep it up!"
                    elif attendance >= required:
                        response += "👍 Good attendance! Stay consistent!"
                    else:
                        response += "⚠️ Warning: Below minimum! Attend classes regularly!"
                    
                    return response
                    
        except Exception as e:
            print(f"Error fetching attendance: {e}")
        
        # Fallback response
        return f"{empathy}\n\nTo view your attendance, please make sure you're logged in. Your attendance percentage will be displayed here! 📊"
    
    # Privacy - Check for other students' results FIRST (before marks query)
    elif any(phrase in message_lower for phrase in ['other result', 'other student', 'someone else', 'classmate result', 'friend result', 'other marks', 'others result', 'other people']):
        responses = [
            "🔒 I'm sorry, but I cannot show you other students' results due to **privacy and data protection policies**.\n\nEach student's academic information is confidential and can only be accessed by:\n✓ The student themselves\n✓ Authorized faculty members\n✓ College administration\n\nYou can only view your own results. This protects everyone's privacy! 🛡️",
            "🔐 I understand you're curious, but I cannot display other students' results.\n\n**Why?**\n• Privacy Protection 🛡️\n• Data Security 🔒\n• College Policy 📋\n• Student Confidentiality 🤐\n\nYour academic records are private, and so are theirs! You can only access your own information. 📊",
            "⚠️ Access Denied!\n\nI cannot show other students' results due to:\n\n🔒 **Privacy Regulations**\nStudent data is protected under privacy laws.\n\n📋 **College Policy**\nAcademic records are strictly confidential.\n\n🛡️ **Data Protection**\nEach student can only view their own information.\n\nThis policy protects YOUR privacy too! 💙"
        ]
        return random.choice(responses)
    
    # Marks/Grades queries
    elif any(word in message_lower for word in ['marks', 'grades', 'score', 'result', 'performance']):
        try:
            if user_id:
                cur = mysql.connection.cursor()
                
                # Get student info
                cur.execute("""
                    SELECT u.username, s.roll_number, s.department 
                    FROM users u 
                    LEFT JOIN student_info s ON u.id = s.user_id 
                    WHERE u.id = %s
                """, (user_id,))
                student = cur.fetchone()
                
                # Check if asking for specific subject
                specific_subject = None
                subject_keywords = {
                    'advanced java': 'Advanced Java',
                    'java': 'Advanced Java',
                    'data communication': 'Data Communication and Networking',
                    'dcn': 'Data Communication and Networking',
                    'networking': 'Data Communication and Networking',
                    'php': 'PHP with MySQL',
                    'mysql': 'PHP with MySQL',
                    'php with mysql': 'PHP with MySQL',
                    'website framework': 'Implementation of Website Framework II',
                    'framework': 'Implementation of Website Framework II',
                    'software engineering': 'Software Engineering',
                    'software': 'Software Engineering'
                }
                
                for keyword, subject_name in subject_keywords.items():
                    if keyword in message_lower:
                        specific_subject = subject_name
                        break
                
                if specific_subject:
                    # Get marks for specific subject
                    cur.execute("""
                        SELECT subject, marks, total_marks, exam_date 
                        FROM marks 
                        WHERE user_id = %s AND subject = %s
                    """, (user_id, specific_subject))
                    mark = cur.fetchone()
                    cur.close()
                    
                    if student and mark:
                        name = student[0]
                        roll_no = student[1] if student[1] else 'N/A'
                        subject, marks_obtained, total, exam_date = mark
                        percentage = (marks_obtained / total) * 100
                        
                        response = f"{empathy}\n\n📊 **Marks for {subject}**\n\n"
                        response += f"👤 **Name:** {name}\n"
                        response += f"🎓 **Enrollment:** {roll_no}\n\n"
                        response += f"📝 **Subject:** {subject}\n"
                        response += f"📈 **Marks:** {marks_obtained}/{total}\n"
                        response += f"📊 **Percentage:** {percentage:.1f}%\n"
                        response += f"📅 **Exam Date:** {exam_date.strftime('%d/%m/%Y')}\n\n"
                        
                        if percentage >= 90:
                            response += "🌟 Excellent! Outstanding performance!"
                        elif percentage >= 80:
                            response += "💪 Great work! Keep it up!"
                        elif percentage >= 70:
                            response += "👍 Good job! Well done!"
                        elif percentage >= 60:
                            response += "📚 Passed! Keep improving!"
                        else:
                            response += "⚠️ Need improvement. Work harder!"
                        
                        return response
                    else:
                        return f"{empathy}\n\n📊 No marks found for {specific_subject}. Please check the subject name or wait for results to be uploaded! 📚"
                
                else:
                    # Get all marks
                    cur.execute("""
                        SELECT subject, marks, total_marks, exam_date 
                        FROM marks 
                        WHERE user_id = %s 
                        ORDER BY exam_date
                    """, (user_id,))
                    marks = cur.fetchall()
                    cur.close()
                    
                    if student and marks:
                        name = student[0]
                        roll_no = student[1] if student[1] else 'N/A'
                        department = student[2] if student[2] else 'N/A'
                        
                        # Calculate average
                        total_marks_sum = sum(m[1] for m in marks)
                        avg_marks = total_marks_sum / len(marks) if marks else 0
                        
                        # Build response
                        response = f"{empathy}\n\n📊 **Mid-Term Exam Results**\n\n"
                        response += f"👤 **Name:** {name}\n"
                        response += f"🎓 **Enrollment:** {roll_no}\n"
                        response += f"🏫 **Department:** {department}\n"
                        response += f"\n📝 **Subject-wise Marks:**\n\n"
                        
                        for subject, marks_obtained, total, exam_date in marks:
                            percentage = (marks_obtained / total) * 100
                            response += f"• **{subject}**\n"
                            response += f"  Marks: {marks_obtained}/{total} ({percentage:.1f}%)\n"
                            response += f"  Date: {exam_date.strftime('%d/%m/%Y')}\n\n"
                        
                        response += f"📈 **Overall Average:** {avg_marks:.2f}%\n\n"
                        
                        if avg_marks >= 90:
                            response += "🌟 Outstanding performance! Keep it up!"
                        elif avg_marks >= 80:
                            response += "💪 Great work! You're doing excellent!"
                        elif avg_marks >= 70:
                            response += "👍 Good job! Keep pushing forward!"
                        else:
                            response += "📚 Keep working hard! You can improve!"
                        
                        return response
                    elif student:
                        return f"{empathy}\n\n📊 No marks found yet! Your exam results will be available here once they're uploaded. Stay tuned! 📚"
                    
        except Exception as e:
            print(f"Error fetching marks: {e}")
        
        # Fallback response
        return f"{empathy}\n\nTo view your marks, please make sure:\n✓ You're logged in\n✓ Your results have been uploaded\n\nCheck back soon! 📊"
    
    # Library queries
    elif any(word in message_lower for word in ['library', 'book', 'study', 'reading']):
        responses = [
            f"{empathy}\n\nLibrary info coming right up! 📚\n\n🕐 Weekday hours: 8:00 AM - 8:00 PM\n🕐 Weekend hours: 9:00 AM - 5:00 PM\n\nYou can search and reserve books online through the library portal. Pro tip: The library is usually quieter in the mornings if you need a peaceful study spot! 🤫",
            f"{empathy}\n\nThe library is your friend! 📖\n\nOpen from 8 AM to 8 PM on weekdays (9 AM - 5 PM weekends). You can browse and reserve books online before heading there. \n\nNeed help finding a specific book or resource? Just let me know! 🔍"
        ]
        return random.choice(responses)
    
    # Exam queries
    elif any(word in message_lower for word in ['exam', 'test', 'midterm', 'final', 'end term', 'endterm']):
        responses = [
            f"{empathy}\n\n📝 **End-Term Exam Schedule**\n\n🗓️ **Start Date:** 13th November 2025\n\n📋 **Important Information:**\n✓ Detailed timetable will be released soon\n✓ Keep checking the notice board and portal\n✓ Exam hall assignments will be posted 3 days before\n✓ Bring your ID card and admit card\n\nStart preparing early and you'll ace them! 💪",
            f"{empathy}\n\n📚 **Exam Alert!**\n\nYour **End-Term exams** start on **13th November 2025**! 📅\n\n⏰ **What to do now:**\n• Keep checking for the detailed timetable\n• Start your preparation\n• Organize your study materials\n• Review all subjects regularly\n\nThe timetable will be announced soon. Stay tuned! 🎯",
            f"{empathy}\n\n🎓 **End-Term Examination**\n\n📅 **Exam Start Date:** 13/11/2025\n\n📢 **Updates:**\n• Detailed timetable: Coming soon\n• Check portal regularly for updates\n• Subject-wise schedule will be posted shortly\n\nRemember: Consistent preparation beats last-minute cramming! You've got this! 💙"
        ]
        return random.choice(responses)
    
    # Thanks
    elif any(word in message_lower for word in ['thank', 'thanks', 'appreciate']):
        responses = [
            "You're very welcome! 😊 That's what I'm here for! Need anything else?",
            "Happy to help! 💙 Feel free to ask me anything, anytime!",
            "My pleasure! 🌟 I'm always here if you need me!",
            "Anytime! 😄 Don't hesitate to reach out if you have more questions!"
        ]
        return random.choice(responses)
    
    # Goodbye
    elif any(word in message_lower for word in ['bye', 'goodbye', 'see you', 'later']):
        responses = [
            "See you later! 👋 Have a great day ahead!",
            "Goodbye! 😊 Come back anytime you need help!",
            "Take care! 🌟 I'll be here whenever you need me!",
            "Catch you later! 💙 Good luck with everything!"
        ]
        return random.choice(responses)
    
    else:
        # Try OpenAI if API key is set
        if openai.api_key:
            try:
                response = openai.ChatCompletion.create(
                    model="gpt-3.5-turbo",
                    messages=[
                        {"role": "system", "content": "You are CampusMate, a friendly and helpful college assistant chatbot. Respond naturally and conversationally. Use emojis occasionally. Keep responses concise but warm."},
                        {"role": "user", "content": message}
                    ],
                    max_tokens=150
                )
                return f"{empathy}\n\n{response.choices[0].message.content}"
            except:
                pass
        
        # Fallback responses
        fallbacks = [
            f"{empathy}\n\nHmm, I'm not quite sure about that one! 🤔 But I'm great at helping with:\n• Class schedules & timetables\n• Upcoming events & fests\n• Attendance & marks\n• Faculty information\n• Library hours\n• Exam schedules\n\nWhat would you like to know?",
            f"{empathy}\n\nI want to help, but I need a bit more clarity! 😅 I'm really good at answering questions about:\n\n📚 Academic stuff (classes, exams, marks)\n🎉 Campus events\n👥 Faculty contacts\n📖 Library info\n\nCould you rephrase your question?",
            f"{empathy}\n\nOoh, that's a tricky one! 💭 I specialize in college-related queries like schedules, events, attendance, and more. Try asking me something like:\n• 'What's my timetable?'\n• 'Show upcoming events'\n• 'Check my attendance'\n\nWhat can I help you with?"
        ]
        return random.choice(fallbacks)

@app.route('/')
def index():
    """Landing page - redirect to login or chat"""
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    """User login page"""
    if request.method == 'POST':
        data = request.get_json()
        email = data.get('email')
        password = data.get('password')
        
        cur = mysql.connection.cursor()
        cur.execute("SELECT * FROM users WHERE email = %s", (email,))
        user = cur.fetchone()
        cur.close()
        
        if user and check_password_hash(user[3], password):
            session['user_id'] = user[0]
            session['username'] = user[1]
            session['email'] = user[2]
            return jsonify({'success': True, 'message': 'Login successful!'})
        else:
            return jsonify({'success': False, 'message': 'Invalid credentials!'})
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    """User registration page"""
    if request.method == 'POST':
        data = request.get_json()
        username = data.get('username')
        email = data.get('email')
        password = data.get('password')
        
        hashed_password = generate_password_hash(password)
        
        try:
            cur = mysql.connection.cursor()
            cur.execute("INSERT INTO users (username, email, password) VALUES (%s, %s, %s)",
                       (username, email, hashed_password))
            mysql.connection.commit()
            cur.close()
            return jsonify({'success': True, 'message': 'Registration successful!'})
        except:
            return jsonify({'success': False, 'message': 'Email already exists!'})
    
    return render_template('register.html')

@app.route('/dashboard')
def dashboard():
    """User dashboard with stats and chat"""
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    quote = random.choice(QUOTES)
    return render_template('dashboard.html', username=session['username'], quote=quote)

@app.route('/chat', methods=['POST'])
def chat():
    """Handle chat messages"""
    if 'user_id' not in session:
        return jsonify({'error': 'Not authenticated'}), 401
    
    data = request.get_json()
    message = data.get('message', '')
    user_id = session['user_id']
    
    # Get AI response
    response = get_ai_response(message, user_id)
    
    # Store in database
    cur = mysql.connection.cursor()
    cur.execute("INSERT INTO chat_history (user_id, message, response, timestamp) VALUES (%s, %s, %s, %s)",
               (user_id, message, response, datetime.now()))
    mysql.connection.commit()
    cur.close()
    
    return jsonify({'response': response})

@app.route('/suggestions', methods=['POST'])
def suggestions():
    """Get smart suggestions based on partial input"""
    data = request.get_json()
    partial = data.get('partial', '').lower()
    
    all_suggestions = [
        "Show my timetable",
        "What are upcoming events?",
        "Check my attendance",
        "Show my marks",
        "Faculty contact information",
        "Library hours",
        "Exam schedule",
        "Campus map",
        "Hostel information",
        "Cafeteria menu"
    ]
    
    if partial:
        suggestions = [s for s in all_suggestions if partial in s.lower()]
    else:
        suggestions = all_suggestions[:5]
    
    return jsonify({'suggestions': suggestions})

@app.route('/events')
def get_events():
    """Get upcoming campus events"""
    if 'user_id' not in session:
        return jsonify({'error': 'Not authenticated'}), 401
    
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM events WHERE event_date >= CURDATE() ORDER BY event_date LIMIT 5")
    events = cur.fetchall()
    cur.close()
    
    events_list = [{'id': e[0], 'title': e[1], 'description': e[2], 'date': e[3].strftime('%Y-%m-%d')} for e in events]
    return jsonify({'events': events_list})

# Admin routes removed as per requirement

@app.route('/logout')
def logout():
    """Logout user"""
    session.clear()
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)
