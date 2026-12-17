from flask import Flask, render_template, request
import re

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


def contains_any(message, keywords):
    return any(word in message for word in keywords)


def get_reply(message):
    msg = message.lower().strip()
    msg = re.sub(r"[^a-z0-9+#.\s]", " ", msg)
    msg = re.sub(r"\s+", " ", msg).strip()

    if not msg:
        return "Please type a question. I can help you with Python, courses, skills, resumes, careers and learning roadmaps."

    # GREETINGS
    if msg in ["hi", "hello", "hey", "good morning",
               "good afternoon", "good evening", "hi there"]:
        return (
            "Hello! Welcome to the Student Skill & Career Centre! "
            "I can help you with Python, NumPy, Pandas, SQL, courses, "
            "skills, resumes, internships, careers and interview preparation."
        )

    # NUMPY
    if "numpy" in msg or "num py" in msg:
        if contains_any(msg, ["array", "create", "1d", "2d", "3d"]):
            return (
                "NumPy arrays store numerical data efficiently. You can create "
                "arrays using np.array([1, 2, 3]). A 1D array is like a list, "
                "a 2D array has rows and columns, and a 3D array has multiple "
                "2D layers. Import NumPy using: import numpy as np"
            )
        return (
            "NumPy stands for Numerical Python. It is a Python library used "
            "for numerical calculations, multidimensional arrays, mathematical "
            "operations and scientific computing. Install it with pip install numpy "
            "and import it using import numpy as np."
        )

    # PANDAS
    if "pandas" in msg:
        if "series" in msg and "dataframe" in msg:
            return (
                "A Pandas Series is a one-dimensional labelled data structure. "
                "A DataFrame is a two-dimensional table with rows and columns."
            )
        if contains_any(msg, ["missing", "null", "nan", "missing data"]):
            return (
                "Pandas handles missing data using isnull() or isna() to find "
                "missing values, dropna() to remove them and fillna() to replace "
                "them with suitable values."
            )
        if "groupby" in msg:
            return (
                "The Pandas groupby() function groups rows based on one or more "
                "columns. You can then calculate summaries such as sum(), mean() "
                "and count() for each group."
            )
        if "pivot" in msg:
            return (
                "A Pandas pivot table summarizes data by grouping rows and "
                "columns and applying calculations such as sum, mean or count. "
                "It can be created using df.pivot_table()."
            )
        return (
            "Pandas is a Python library for data analysis and manipulation. "
            "Its main data structures are Series and DataFrame. It helps read, "
            "clean, filter, organize and analyse datasets."
        )

    # PYTHON CONCEPTS
    if contains_any(msg, ["list vs tuple", "list and tuple",
                          "difference between list and tuple",
                          "difference between a list", "tuple and list"]):
        return (
            "A list is mutable, meaning its elements can be changed. "
            "A tuple is immutable, meaning its elements cannot be changed "
            "after creation. Lists use square brackets [] and tuples use parentheses ()."
        )

    if contains_any(msg, ["dictionary", "dict in python", "python dict"]):
        return (
            "A Python dictionary stores data as key-value pairs. "
            "Example: student = {'name': 'Kavi', 'age': 19}. "
            "Access a value using its key, such as student['name']."
        )

    if contains_any(msg, ["loop", "for loop", "while loop"]):
        return (
            "Loops repeat a block of code. A for loop iterates over a sequence "
            "such as a list or range. A while loop repeats while its condition "
            "is True. Example: for i in range(3): print(i)"
        )

    if contains_any(msg, ["function", "def in python", "python functions"]):
        return (
            "A function is a reusable block of code that performs a task. "
            "In Python, define one using def. Example: "
            "def greet(): print('Hello') . Call it using greet()."
        )

    if contains_any(msg, ["variable", "data type", "data types"]):
        return (
            "A variable stores a value. Example: age = 19. Common Python data "
            "types include int for integers, float for decimals, str for text, "
            "bool for True or False, and list for collections of items."
        )

    if contains_any(msg, ["if else", "if statement", "conditional statement",
                          "condition in python"]):
        return (
            "Conditional statements help a program make decisions. Python uses "
            "if, elif and else. Example: if mark >= 35: print('Pass') "
            "else: print('Fail'). Indentation is important."
        )

    if contains_any(msg, ["class and object", "object oriented",
                          "oops in python", "oop in python"]):
        return (
            "Object-oriented programming (OOP) organizes code using classes "
            "and objects. A class is a blueprint, while an object is an instance "
            "of that class. OOP includes concepts such as inheritance, "
            "encapsulation, polymorphism and abstraction."
        )

    if contains_any(msg, ["exception", "error handling", "try except"]):
        return (
            "Exception handling helps a program handle errors without stopping "
            "unexpectedly. Python uses try and except to catch errors. "
            "The finally block can run cleanup code whether an error occurs or not."
        )

    if contains_any(msg, ["string", "strings in python"]):
        return (
            "A string is a sequence of characters used to represent text in "
            "Python. Strings can be written using single or double quotes. "
            "Example: name = 'Kavi'. Useful operations include lower(), upper() "
            "and split()."
        )

    if contains_any(msg, ["python operator", "operators in python"]):
        return (
            "Python operators perform operations on values. Common types are "
            "arithmetic (+, -, *, /), comparison (==, >, <), logical (and, or, not) "
            "and assignment (=, +=)."
        )

    if contains_any(msg, ["what is python", "python programming",
                          "learn python", "python basics", "python language"]):
        return (
            "Python is a beginner-friendly programming language used in "
            "automation, web development, data analysis, AI and machine learning. "
            "Start with variables, data types, conditions, loops, functions, "
            "lists and dictionaries."
        )

    # SQL AND DATABASES
    if "sql" in msg or "structured query language" in msg:
        if "join" in msg:
            return (
                "SQL JOIN combines related rows from tables. INNER JOIN returns "
                "matching rows, LEFT JOIN keeps all rows from the left table, "
                "RIGHT JOIN keeps all rows from the right table, and FULL OUTER "
                "JOIN keeps matching and non-matching rows from both tables "
                "where supported."
            )
        if "group by" in msg:
            return (
                "SQL GROUP BY groups rows with the same values so aggregate "
                "functions such as COUNT(), SUM() and AVG() can calculate "
                "results for each group."
            )
        if "select" in msg or "query" in msg:
            return (
                "SQL retrieves and manages data in relational databases. "
                "Example: SELECT name FROM students WHERE mark >= 35; "
                "This selects the names of students whose marks are at least 35."
            )
        return (
            "SQL stands for Structured Query Language. It is used to retrieve, "
            "insert, update and delete data in relational databases. Learn "
            "SELECT, WHERE, ORDER BY, GROUP BY, JOIN and aggregate functions."
        )

    # MACHINE LEARNING AND AI
    if contains_any(msg, ["machine learning", " ml "]):
        return (
            "Machine Learning is a branch of AI that enables computers to learn "
            "patterns from data. Its main types include supervised, unsupervised "
            "and reinforcement learning. Begin with Python, statistics, data "
            "preparation and simple prediction projects."
        )

    if contains_any(msg, ["artificial intelligence", "what is ai",
                          " ai ", "deep learning", "neural network"]):
        return (
            "Artificial Intelligence (AI) is the field of creating systems "
            "that perform tasks requiring abilities such as learning, reasoning "
            "or understanding language. Related topics include machine learning, "
            "deep learning and natural language processing."
        )

    if contains_any(msg, ["data science", "data scientist"]):
        return (
            "Data Science uses programming, statistics and domain knowledge "
            "to extract insights from data. Learn Python, SQL, NumPy, Pandas, "
            "visualisation and machine learning, then build practical projects."
        )

    # COURSES
    if contains_any(msg, ["free course", "free courses"]):
        return (
            "You can explore free learning resources from Kaggle Learn, "
            "freeCodeCamp, Microsoft Learn and official Python documentation. "
            "Check the current course content and certificate conditions."
        )

    if contains_any(msg, ["course", "courses", "certification", "certificate"]):
        return (
            "Useful courses for an AI & Data Science student include Python "
            "programming, SQL, statistics, NumPy and Pandas, data visualisation, "
            "machine learning and cloud fundamentals. Practise each topic and "
            "build projects alongside your courses."
        )

    # SKILLS
    if contains_any(msg, ["communication skill", "soft skill"]):
        return (
            "Important soft skills include communication, teamwork, time "
            "management, adaptability and problem-solving. Practise presentations, "
            "group discussions and explaining your projects clearly."
        )

    if contains_any(msg, ["technical skill", "technical skills", "skills needed",
                          "important skills", "improve my skills", "improve skills"]):
        return (
            "Important technical skills for AI & Data Science include Python, "
            "SQL, statistics, data structures, NumPy, Pandas, data visualisation "
            "and machine learning. Choose skills for your target role and practise "
            "them through small projects."
        )

     # RESUME PREPARATION
    if contains_any(msg, ["resume", "cv", "career objective"]):
        if contains_any(msg, ["skill", "skills"]):
            return (
                "Important resume skills for an AI & Data Science student "
                "include Python, SQL, NumPy, Pandas, statistics and data "
                "visualisation. Add only the skills you know and can explain "
                "during an interview."
            )

        if "objective" in msg:
            return (
                "Resume objective example: Motivated AI & Data Science student "
                "with foundational knowledge of Python and SQL, eager to apply "
                "analytical skills through practical projects. Personalise this "
                "statement based on your actual skills and goals."
            )

        if "project" in msg:
            return (
                "To add a project to your resume, mention the project title, "
                "problem solved, technologies used, main features and your "
                "contribution. Include genuine results and keep the description "
                "short and clear."
            )

        if contains_any(msg, ["mistake", "avoid", "error"]):
            return (
                "Avoid spelling mistakes, unclear formatting, unnecessary "
                "personal details, false skill claims and long paragraphs. "
                "Check all dates, contact details and project information."
            )

        if contains_any(msg, ["fresher", "format", "structure", "prepare", "make", "create"]):
            return (
                "A fresher resume should include: 1. Contact details "
                "2. Career objective 3. Education 4. Technical skills "
                "5. Academic projects 6. Certifications 7. Achievements. "
                "Keep it concise, readable and truthful."
            )

        return (
            "I can help with resume preparation, skills to include, career "
            "objectives, academic projects, resume format and common mistakes. "
            "Ask me a specific resume question!"
        )

    # LEARNING ROADMAP
    if contains_any(msg, ["roadmap", "study plan", "learning path",
                          "learn from scratch", "step by step",
                          "six month", "6 month", "what should i learn after"]):
        return (
            "Beginner learning roadmap:\n"
            "1. Learn Python basics and practise small programs.\n"
            "2. Learn SQL and database concepts.\n"
            "3. Study basic statistics and problem-solving.\n"
            "4. Practise NumPy and Pandas.\n"
            "5. Learn data visualisation using Power BI or Tableau.\n"
            "6. Explore machine learning basics.\n"
            "7. Build projects, document them on GitHub and practise interviews.\n"
            "Adjust the timeline to your college schedule."
        )

    # INTERNSHIPS
    if contains_any(msg, ["internship", "internships", "intern "]):
        return (
            "To prepare for internships, choose a target role, practise its "
            "required skills, build one or two projects and prepare a resume. "
            "Look at verified company career pages, LinkedIn Jobs, Internshala "
            "and your college placement portal. Never pay someone who promises "
            "to guarantee an internship."
        )

    # INTERVIEW PREPARATION
    if contains_any(msg, ["interview", "hr question", "technical question",
                          "self introduction", "introduce yourself"]):
        return (
            "Prepare for interviews by practising self-introduction, Python "
            "basics, SQL, problem-solving and questions related to your projects. "
            "For HR rounds, prepare honest examples of your strengths, learning "
            "goals and teamwork."
        )

    # CAREER GUIDANCE
    if contains_any(msg, ["data analyst"]):
        return (
            "A Data Analyst studies data to identify patterns and communicate "
            "insights. Useful skills include Excel, SQL, Python, statistics and "
            "Power BI or Tableau. Practise by analysing a dataset and presenting "
            "your findings in a dashboard."
        )

    if contains_any(msg, ["data engineer"]):
        return (
            "A Data Engineer builds systems and pipelines to collect, transform "
            "and store data. Useful skills include SQL, Python, databases, ETL, "
            "data warehouses and cloud fundamentals."
        )

    if contains_any(msg, ["ai engineer"]):
        return (
            "An AI Engineer builds applications using AI models and related "
            "tools. Start with Python, mathematics, machine learning and data "
            "handling, then learn model evaluation and deployment."
        )

    if contains_any(msg, ["career", "job", "placement", "salary", "package"]):
        return (
            "Career options for AI & Data Science students include Data Analyst, "
            "Data Scientist, Data Engineer, AI Engineer and Python Developer. "
            "Build relevant skills, create projects, prepare a resume and practise "
            "interviews. Salary and opportunities vary by role, company, location "
            "and experience."
        )

    # GITHUB AND PROJECTS
    if "github" in msg:
        return (
            "GitHub helps you store and showcase coding projects. Add a README "
            "describing the project purpose, features, technologies, setup steps "
            "and screenshots. Never upload passwords or private keys."
        )

    if "project" in msg:
        return (
            "Beginner project ideas include a student performance dashboard, "
            "sales data analysis, a resume screening prototype and this career "
            "guidance chatbot. Explain the problem, features, technologies, "
            "testing and results in your report."
        )

    # GENERAL DEFINITIONS
    if msg.startswith("what is ") or msg.startswith("define "):
        topic = msg.replace("what is ", "", 1).replace("define ", "", 1).strip(" .")
        return (
            f"{topic.capitalize()} is a topic I can help explain. "
            "Please ask about it in the context of Python, data science, "
            "courses, technical skills or career preparation so I can give "
            "a more specific answer."
        )

    # DEFAULT RESPONSE
    return (
        "I'm your Student Skill & Career Centre assistant. I can answer "
        "questions about Python, NumPy, Pandas, SQL, AI, Machine Learning, "
        "courses, technical skills, resumes, learning roadmaps, internships, "
        "careers and interview preparation. Try asking: 'What is NumPy?'"
    )


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    message = data.get("message", "")
    reply = get_reply(str(message))
    return {"reply": reply}


if __name__ == "__main__":
    app.run(debug=True)