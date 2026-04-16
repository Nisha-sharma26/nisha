import streamlit as st

# Top Center Name
c1, c2, c3 = st.columns([1, 4, 1])
c2.markdown("<h1 style='text-align: center; color: #00FF00;'>Nisha Sharma</h1>", unsafe_allow_html=True)

# Tabs
t1, t2, t3, t4, t5, t6 = st.tabs([
    "About Me🙋‍♀️", "Education🎓", "Certification📜",
    "Award🏅", "Projects📁", "Contact Me📞"
])

# About Me
t1.title("About Me🙋‍♀️")
b1, b2 = t1.columns([3, 1])

b1.write('''I am a passionate and dedicated Bacholer of Computer Appliocation (BCA)
         student with a strong foundationin computer science, programming, and software 
         development. I thrive on learing and applying, consistently aiming to 
         innovate and excel in the dynamic IT landscape.I have a strong interest in
         building modern and efficient web applications using Python.''')

b2.image("img.jpeg", width=200)

b1.write('''I am focused on becoming a Python Web Developer.
         I enjoy learning new technologies, exploring backend development, 
         and creating projects that solve real-world problems. My goal is to become a skilled, 
         industry-ready Python Web Developer and contribute to meaningful projects.''')

# Education
t2.title("Education🎓")
t2.write('''Bachelor of Computer Applications (BCA)
Final Semester (2023 – 2026)

I am currently in the final semester of my Bachelor of Computer Applications program, where I have developed a strong foundation in computer science and software development. My coursework has covered key areas such as programming, database management, web development, and computer networks.

Throughout my academic journey, I have gained practical knowledge by working on projects like a To-Do List application and a Hotel Management System, which enhanced my technical and problem-solving skills.

I have also developed a good understanding of technologies such as Python Streamlit, HTML, CSS, JavaScript, PHP, and MySQL, along with concepts like data structures and system design.

Key Highlights:

* Strong foundation in programming and web development
* Hands-on experience through academic projects
* Good understanding of database management systems
* Ability to work independently as well as in a team''')

# Certification
t3.header("Certification📜")

t3.subheader("Python for Beginners")
t3.write('''Successfully completed a certification course in Python programming, gaining a strong foundation in core concepts such as variables, data types, control structures, functions, and basic object-oriented programming. Developed hands-on experience through practical exercises and mini-projects, enhancing problem-solving and logical thinking skills. 
         This certification has strengthened my ability to write efficient Python code and build simple applications.''')
t3.link_button("Go to my Certification", "https://simpli-web.app.link/e/0EnspgEkSYb")

t3.subheader("Python Pandas Basics Course")
t3.write('''Successfully completed a certification course in Python Pandas, gaining foundational knowledge in data analysis and manipulation. Learned how to work with datasets, perform data cleaning, filtering, and basic data visualization using Pandas.
          Developed skills in handling real-world data and extracting meaningful insights efficiently.''')
t3.link_button("Go to my Certification", "https://simpli-web.app.link/e/xwMYR4lYTYb")

t3.subheader("Canva for Beginners")
t3.write('''Successfully completed a certification course focused on mastering the fundamentals of Canva for creative design. Gained hands-on experience in designing visually appealing web pages, posters, and social media graphics using Canva’s intuitive tools and templates.
          Developed skills in layout design, color selection, typography, and visual storytelling to create engaging and professional designs. This certification enhanced my creativity and ability to communicate ideas effectively through digital design.''')
t3.link_button("Go to my Certification", "https://simpli-web.app.link/e/ZudELKTCn2b")

# Award
t4.header("Award🏅")
t4.subheader("Award")
t4.write('''I have actively participated in a Hackathon event, where I 
         showcased my problem-solving skills, teamwork, and creativity, and earned 
         a participation certificate for my contribution.''')
t4.image("Hackathon.jpg", width=200)

# Projects
t5.title("Project📁")

t5.header('''1. To-Do List Web Application
Technologies Used: HTML, CSS, JavaScript''')
t5.write('''I made a To-Do List web application that helps people manage their tasks. The To-Do List web application is easy to use and works well on devices. Users of the To-Do List web application can add tasks change old tasks remove tasks they do not need and mark tasks as done. The To-Do List web application is designed to help people get work done with a simple and easy to use interface.
Key Features:
* Add tasks to the To-Do List web application
* Update tasks in the To-Do List web application
* Delete tasks from the To-Do List web application
* Mark tasks, in the To-Do List web application as done or not done
* See task updates in time without reloading the page
* The To-Do List web application has an easy to use interface''')

t5.header('''2. Hotel Management System
Technologies Used:HTML, CSS, JS''')
t5.write('''Designed and developed a web-based Hotel Management System to automate hotel operations such as room booking, customer management, and billing. The system provides separate interfaces for users and administrators to ensure smooth functionality and data handling.
Key Features:

* Online room booking and reservation system
* Customer registration and login functionality
* Admin panel to manage rooms, bookings, and users''')

# Contact
t6.header("Contact Me📞")
t6.info("Get in Touch")
t6.write("Phone No.: 9794441215")
t6.link_button("Linkedin", "https://www.linkedin.com/in/nisha-sharma-01223738a/")
t6.link_button("Github", "https://github.com/Nisha-sharma26")
t6.link_button("Email", "https://mail.google.com/mail/?view=cm&fs=1&to=missnishasharma026@gmail.com")