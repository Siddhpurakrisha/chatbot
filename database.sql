-- CampusMate Database Schema
-- Create database and tables for the college assistant chatbot

CREATE DATABASE IF NOT EXISTS campusmate;
USE campusmate;

-- Users table
CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    is_admin BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Chat history table
CREATE TABLE IF NOT EXISTS chat_history (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    message TEXT NOT NULL,
    response TEXT NOT NULL,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- Events table
CREATE TABLE IF NOT EXISTS events (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    description TEXT,
    event_date DATE NOT NULL,
    event_time TIME,
    location VARCHAR(200),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- FAQ table
CREATE TABLE IF NOT EXISTS faq (
    id INT AUTO_INCREMENT PRIMARY KEY,
    question TEXT NOT NULL,
    answer TEXT NOT NULL,
    category VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Student info table (for dashboard)
CREATE TABLE IF NOT EXISTS student_info (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    roll_number VARCHAR(50),
    department VARCHAR(100),
    semester INT,
    attendance_percentage DECIMAL(5,2) DEFAULT 0.00,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- Marks table
CREATE TABLE IF NOT EXISTS marks (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    subject VARCHAR(100) NOT NULL,
    marks INT NOT NULL,
    total_marks INT DEFAULT 100,
    exam_type VARCHAR(50),
    exam_date DATE,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- Announcements table
CREATE TABLE IF NOT EXISTS announcements (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    content TEXT NOT NULL,
    priority ENUM('low', 'medium', 'high') DEFAULT 'medium',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Attendance records table (detailed attendance tracking)
CREATE TABLE IF NOT EXISTS attendance (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    subject VARCHAR(100) NOT NULL,
    date DATE NOT NULL,
    status ENUM('present', 'absent', 'late', 'excused') DEFAULT 'present',
    remarks TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- Exam timetable table
CREATE TABLE IF NOT EXISTS exam_timetable (
    id INT AUTO_INCREMENT PRIMARY KEY,
    subject VARCHAR(100) NOT NULL,
    exam_type VARCHAR(50) NOT NULL,
    exam_date DATE NOT NULL,
    start_time TIME NOT NULL,
    end_time TIME NOT NULL,
    room_number VARCHAR(50),
    department VARCHAR(100),
    semester INT,
    instructions TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Admin user removed as per requirement

-- Insert student data
-- Note: Passwords are enrollment numbers. Run setup_complete.py to hash them properly.
INSERT INTO users (id, username, email, password, is_admin) VALUES
(1, 'BAGBAN MO FAZIL JAKIR HUSEN', '2302106001@campusmate.com', '2302106001', FALSE),
(2, 'BAMANIYA KAJALBEN RAMANBHAI', '2302106002@campusmate.com', '2302106002', FALSE),
(3, 'BHANUSHALI AARATI DIPAK', '2302106003@campusmate.com', '2302106003', FALSE),
(4, 'BHATT DARSHANKUMAR HARSHESHBHAI', '2302106004@campusmate.com', '2302106004', FALSE),
(5, 'BHAVSAR HITVIK MEHULKUMAR', '2302106005@campusmate.com', '2302106005', FALSE),
(6, 'BHUT MILAN ARVINDBHAI', '2302106006@campusmate.com', '2302106006', FALSE),
(7, 'CHAUDHARY ANUJ GIRISHBHAI', '2302106007@campusmate.com', '2302106007', FALSE),
(8, 'CHAUHAN JANVI JAYESHBHAI', '2302106008@campusmate.com', '2302106008', FALSE),
(9, 'CHEVLI MO.HUSAIN MO.FAISAL', '2302106010@campusmate.com', '2302106010', FALSE),
(10, 'Derashri Mann Sachinkumar', '2302106011@campusmate.com', '2302106011', FALSE),
(11, 'DHARMIK ABHAY DEVENDRAKUMAR', '2302106012@campusmate.com', '2302106012', FALSE),
(12, 'DHARMIK SANKET VIKASBHAI', '2302106013@campusmate.com', '2302106013', FALSE),
(13, 'DHOLARIYA HASTIBEN ANILBHAI', '2302106014@campusmate.com', '2302106014', FALSE),
(14, 'DOSHI JAINISH AMITKUMAR', '2302106016@campusmate.com', '2302106016', FALSE),
(15, 'KADIYA KRISH DHAVAL BHAI', '2302106017@campusmate.com', '2302106017', FALSE),
(16, 'LIMBACHIYA SAKSHI KRUSHNAKUMAR', '2302106018@campusmate.com', '2302106018', FALSE),
(17, 'MAHALIYA KRISHNA NARESHBHAI', '2302106019@campusmate.com', '2302106019', FALSE),
(18, 'MAHENDRA PARMAR', '2302106020@campusmate.com', '2302106020', FALSE),
(19, 'MAKADIYA JAIVIN ROHITKUMAR', '2302106021@campusmate.com', '2302106021', FALSE),
(20, 'MAKADIYA JEEYAN ROHITKUMAR', '2302106022@campusmate.com', '2302106022', FALSE),
(21, 'MAKWANA JAY VIPUL', '2302106023@campusmate.com', '2302106023', FALSE),
(22, 'MAKWANA KRISH PANKAJKUMAR', '2302106024@campusmate.com', '2302106024', FALSE),
(23, 'Mansuri Aamir Shabirbhai', '2302106025@campusmate.com', '2302106025', FALSE),
(24, 'MANSURI FARHIN NIHALAHMED', '2302106026@campusmate.com', '2302106026', FALSE),
(25, 'MANSURI MOHMMAD RAZIN MO. RAFIQ', '2302106027@campusmate.com', '2302106027', FALSE),
(26, 'MATVAKURESHI MOHAMAD SARFRAJ SADIQHUSSAIN', '2302106028@campusmate.com', '2302106028', FALSE),
(27, 'MODI VISHWA TANAYKUMAR', '2302106032@campusmate.com', '2302106032', FALSE),
(28, 'MOKARIYA DIVYANG RAMESHBHAI', '2302106033@campusmate.com', '2302106033', FALSE),
(29, 'PANCHAL RIYABEN VIJAYBHAI', '2302106034@campusmate.com', '2302106034', FALSE),
(30, 'PANCHAL TEESHA MANISHBHAI', '2302106035@campusmate.com', '2302106035', FALSE),
(31, 'PAREKH MANAV NIKUNJBHAI', '2302106036@campusmate.com', '2302106036', FALSE),
(32, 'PARMAR ARJUN DINESHBHAI', '2302106037@campusmate.com', '2302106037', FALSE),
(33, 'PARMAR MILAN NAYANKUMAR', '2302106038@campusmate.com', '2302106038', FALSE),
(34, 'PARMAR PRINCE DHARMENDRAKUMAR', '2302106039@campusmate.com', '2302106039', FALSE),
(35, 'PATEL ADITYAKUMAR RAMESHBHAI', '2302106040@campusmate.com', '2302106040', FALSE),
(36, 'PATEL FRINDA UPENDRA', '2302106041@campusmate.com', '2302106041', FALSE),
(37, 'PATEL KRATI JASWANTKUMAR', '2302106042@campusmate.com', '2302106042', FALSE),
(38, 'PATHAN SAAD ATIK KHAN', '2302106043@campusmate.com', '2302106043', FALSE),
(39, 'PATNI SAKIBA MO.SOAEB', '2302106044@campusmate.com', '2302106044', FALSE),
(40, 'PRAJAPATI HIT DINESHBHAI', '2302106045@campusmate.com', '2302106045', FALSE),
(41, 'QURESHI MOHAMMED FAHAD ABID HUSAIN', '2302106046@campusmate.com', '2302106046', FALSE),
(42, 'RAY KASHISH CHIRAGKUMAR', '2302106047@campusmate.com', '2302106047', FALSE),
(43, 'SACHANIYA VISHAL PRAVINKUMAR', '2302106048@campusmate.com', '2302106048', FALSE),
(44, 'SEVAK JUGAL PINALKUMAR', '2302106049@campusmate.com', '2302106049', FALSE),
(45, 'SHAIKH MEHAR SHAIF MD. SAIFUL ISLAM', '2302106050@campusmate.com', '2302106050', FALSE),
(46, 'SHAIKH MOHAMMED ZURES ABDUL MUNAF', '2302106051@campusmate.com', '2302106051', FALSE),
(47, 'SHARMA DEVANG MEHULBHAI', '2302106052@campusmate.com', '2302106052', FALSE),
(48, 'SIDDHPURA KRISHA NARESHKUMAR', '2302106053@campusmate.com', '2302106053', FALSE),
(49, 'SOLANKI MAULIKABEN DASHRATHSINH', '2302106054@campusmate.com', '2302106054', FALSE),
(50, 'SOLANKI MEETKUMAR MANISHBHAI', '2302106055@campusmate.com', '2302106055', FALSE),
(51, 'SOLANKI PARTH BHANUBHAI', '2302106056@campusmate.com', '2302106056', FALSE),
(52, 'Sorathiya Romil Vipulbhai', '2302106057@campusmate.com', '2302106057', FALSE),
(53, 'SOSA VRIJESHKUMAR PRAVINBHAI', '2302106058@campusmate.com', '2302106058', FALSE),
(54, 'VADADORIYA PRIYANK ARVINDBHAI', '2302106059@campusmate.com', '2302106059', FALSE),
(55, 'VADHER DHRUVIL JITENDRA BHAI', '2302106060@campusmate.com', '2302106060', FALSE),
(56, 'VADHER NEHA PARESHBHAI', '2302106061@campusmate.com', '2302106061', FALSE),
(57, 'VYAS RUJU MAHESHBHAI', '2302106062@campusmate.com', '2302106062', FALSE);

-- Sample events
INSERT INTO events (title, description, event_date, event_time, location) VALUES
('Tech Fest 2024', 'Annual technical festival with coding competitions, hackathons, and tech talks', '2024-12-15', '09:00:00', 'Main Auditorium'),
('Cultural Night', 'Celebrate diversity with music, dance, and drama performances', '2024-12-20', '18:00:00', 'Open Air Theatre'),
('Sports Day', 'Inter-department sports competition', '2025-01-05', '08:00:00', 'Sports Complex'),
('Career Fair', 'Meet recruiters from top companies', '2025-01-15', '10:00:00', 'Convention Center'),
('Workshop: AI & ML', 'Hands-on workshop on Artificial Intelligence and Machine Learning', '2024-12-10', '14:00:00', 'CS Lab');

-- Comprehensive FAQs for Students
INSERT INTO faq (question, answer, category) VALUES
-- Academics
('What is my current semester?', 'You can check your current semester in the student dashboard under "Student Info".', 'Academics'),
('How can I check my enrolled subjects?', 'Your enrolled subjects are listed in the "Subjects" section of the dashboard.', 'Academics'),
('How do I update my profile information?', 'Click on "Profile" in the dashboard and update your details. Some changes may require admin approval.', 'Academics'),
('How can I view my marks for an exam?', 'Go to the "Marks" section in your dashboard. Select the exam type and subject to view your scores.', 'Academics'),
('Can I download my mark sheet?', 'Yes, click on "Download Marksheet" in the "Marks" section for a PDF version.', 'Academics'),
('How many credits do I have this semester?', 'Check the "Credits" section in your dashboard to see the total credits enrolled.', 'Academics'),
('How do I apply for course withdrawal or change?', 'Contact the academic office or use the "Course Services" section in the dashboard.', 'Academics'),

-- Attendance
('How do I check my attendance percentage?', 'Go to the "Student Info" section in the dashboard; your attendance percentage is displayed there.', 'Attendance'),
('What should I do if my attendance is low?', 'Contact your course coordinator immediately to discuss any attendance issues.', 'Attendance'),
('How many classes have I missed?', 'Your missed classes are displayed in the "Attendance" section of your dashboard.', 'Attendance'),
('How do I apply for attendance correction?', 'Submit an attendance correction request through the dashboard or contact the admin.', 'Attendance'),

-- Exams
('When is the next exam scheduled?', 'Check the "Exams" section in your dashboard for all upcoming exam dates.', 'Exams'),
('How do I apply for re-evaluation of marks?', 'Submit a re-evaluation request form through the "Exam Services" section or contact the exam office.', 'Exams'),
('What is the total marks for each subject?', 'Total marks for each subject are listed next to your obtained marks in the "Marks" section.', 'Exams'),
('How can I see my previous exam results?', 'Previous exam results are available in the "Marks" section by selecting the exam type and date.', 'Exams'),
('How do I get hall tickets for exams?', 'Hall tickets can be downloaded from the "Exam Services" section in your dashboard.', 'Exams'),

-- Campus / Administration
('How do I contact the college office?', 'Contact details of the college office are available in the "Contact Us" section of the dashboard.', 'Campus'),
('How do I check college announcements?', 'All announcements are available under the "Announcements" tab in the dashboard.', 'Campus'),
('How do I reset my password?', 'Click on "Forgot Password" on the login page and follow the instructions.', 'Campus'),
('Can I update my enrollment number or department?', 'Enrollment number and department cannot be changed by students. Contact admin for corrections.', 'Campus'),
('How do I report a problem with CampusMate?', 'Use the "Report Issue" option in the dashboard or email support@campusmate.com.', 'Campus'),
('How do I get my ID card or library card?', 'Request your ID or library card from the admin office or through the dashboard.', 'Campus'),
('Where can I find college rules or regulations?', 'College rules and regulations are available in the "Policies" section of the dashboard.', 'Campus'),

-- Student Life
('How do I join clubs or student organizations?', 'Check the "Clubs & Societies" section in your dashboard and apply online.', 'Student Life'),
('How do I apply for internships?', 'Internship opportunities are listed in the "Career Services" section of the dashboard.', 'Student Life'),
('How do I check college events or workshops?', 'All college events and workshops are available under the "Events" tab.', 'Student Life'),
('How can I get scholarship information?', 'Scholarship details are available in the "Scholarships" section of the dashboard.', 'Student Life'),
('Where can I find library resources?', 'Library resources are accessible through the "Library" section of the dashboard.', 'Student Life');

-- Student information for all 57 students
INSERT INTO student_info (user_id, roll_number, department, semester, attendance_percentage) VALUES
(1, '2302106001', 'IMSC-CA&IT', 5, 87.50),
(2, '2302106002', 'IMSC-CA&IT', 5, 92.30),
(3, '2302106003', 'IMSC-CA&IT', 5, 78.90),
(4, '2302106004', 'IMSC-CA&IT', 5, 85.60),
(5, '2302106005', 'IMSC-CA&IT', 5, 91.20),
(6, '2302106006', 'IMSC-CA&IT', 5, 88.40),
(7, '2302106007', 'IMSC-CA&IT', 5, 76.80),
(8, '2302106008', 'IMSC-CA&IT', 5, 94.50),
(9, '2302106010', 'IMSC-CA&IT', 5, 82.70),
(10, '2302106011', 'IMSC-CA&IT', 5, 89.30),
(11, '2302106012', 'IMSC-CA&IT', 5, 90.10),
(12, '2302106013', 'IMSC-CA&IT', 5, 86.50),
(13, '2302106014', 'IMSC-CA&IT', 5, 79.20),
(14, '2302106016', 'IMSC-CA&IT', 5, 93.80),
(15, '2302106017', 'IMSC-CA&IT', 5, 84.60),
(16, '2302106018', 'IMSC-CA&IT', 5, 88.90),
(17, '2302106019', 'IMSC-CA&IT', 5, 91.70),
(18, '2302106020', 'IMSC-CA&IT', 5, 77.40),
(19, '2302106021', 'IMSC-CA&IT', 5, 85.20),
(20, '2302106022', 'IMSC-CA&IT', 5, 89.60),
(21, '2302106023', 'IMSC-CA&IT', 5, 92.80),
(22, '2302106024', 'IMSC-CA&IT', 5, 80.50),
(23, '2302106025', 'IMSC-CA&IT', 5, 87.90),
(24, '2302106026', 'IMSC-CA&IT', 5, 95.20),
(25, '2302106027', 'IMSC-CA&IT', 5, 83.40),
(26, '2302106028', 'IMSC-CA&IT', 5, 90.70),
(27, '2302106032', 'IMSC-CA&IT', 5, 86.30),
(28, '2302106033', 'IMSC-CA&IT', 5, 88.10),
(29, '2302106034', 'IMSC-CA&IT', 5, 91.50),
(30, '2302106035', 'IMSC-CA&IT', 5, 79.80),
(31, '2302106036', 'IMSC-CA&IT', 5, 94.10),
(32, '2302106037', 'IMSC-CA&IT', 5, 82.90),
(33, '2302106038', 'IMSC-CA&IT', 5, 87.20),
(34, '2302106039', 'IMSC-CA&IT', 5, 89.40),
(35, '2302106040', 'IMSC-CA&IT', 5, 93.60),
(36, '2302106041', 'IMSC-CA&IT', 5, 78.50),
(37, '2302106042', 'IMSC-CA&IT', 5, 85.80),
(38, '2302106043', 'IMSC-CA&IT', 5, 90.90),
(39, '2302106044', 'IMSC-CA&IT', 5, 84.20),
(40, '2302106045', 'IMSC-CA&IT', 5, 88.70),
(41, '2302106046', 'IMSC-CA&IT', 5, 92.40),
(42, '2302106047', 'IMSC-CA&IT', 5, 81.60),
(43, '2302106048', 'IMSC-CA&IT', 5, 86.90),
(44, '2302106049', 'IMSC-CA&IT', 5, 89.80),
(45, '2302106050', 'IMSC-CA&IT', 5, 91.30),
(46, '2302106051', 'IMSC-CA&IT', 5, 77.90),
(47, '2302106052', 'IMSC-CA&IT', 5, 94.70),
(48, '2302106053', 'IMSC-CA&IT', 5, 83.50),
(49, '2302106054', 'IMSC-CA&IT', 5, 88.20),
(50, '2302106055', 'IMSC-CA&IT', 5, 90.50),
(51, '2302106056', 'IMSC-CA&IT', 5, 85.40),
(52, '2302106057', 'IMSC-CA&IT', 5, 92.10),
(53, '2302106058', 'IMSC-CA&IT', 5, 80.70),
(54, '2302106059', 'IMSC-CA&IT', 5, 87.60),
(55, '2302106060', 'IMSC-CA&IT', 5, 89.20),
(56, '2302106061', 'IMSC-CA&IT', 5, 93.40),
(57, '2302106062', 'IMSC-CA&IT', 5, 84.80);

-- Sample marks

-- Sample announcements
INSERT INTO announcements (title, content, priority) VALUES
('Holiday Notice', 'College will remain closed on December 25th for Christmas.', 'high'),
('Library Extension', 'Library hours extended till 10 PM during exam season.', 'medium'),
('New Course Registration', 'Registration for elective courses opens on December 1st.', 'high');

-- Sample exam timetable (End-Term Exams 2026)
INSERT INTO exam_timetable (subject, exam_type, exam_date, start_time, end_time, room_number, department, semester, instructions) VALUES
('Advanced Java', 'End-Term', '2026-04-10', '10:00:00', '13:00:00', 'Hall A', 'IMSC-CA&IT', 5, 'Bring your ID card and admit card. No electronic devices allowed.'),
('Data Communication and Networking', 'End-Term', '2026-04-12', '10:00:00', '13:00:00', 'Hall A', 'IMSC-CA&IT', 5, 'Calculators are allowed. Bring your own stationery.'),
('PHP with MySQL', 'End-Term', '2026-04-14', '14:00:00', '17:00:00', 'Lab 1', 'IMSC-CA&IT', 5, 'Practical exam. Laptops will be provided.'),
('Implementation of Website Framework II', 'End-Term', '2026-04-16', '10:00:00', '13:00:00', 'Lab 2', 'IMSC-CA&IT', 5, 'Practical exam. Bring your project files on USB drive.'),
('Software Engineering', 'End-Term', '2026-04-18', '14:00:00', '17:00:00', 'Hall B', 'IMSC-CA&IT', 5, 'Theory exam. No books or notes allowed.');
