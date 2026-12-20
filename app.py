
# Covenant University Course Bot
# Built by Levi Akaaza

courses = {
    "alpha": {
        "100 Level": [
            "GST111", "STA111", "TMC111", "PHY119",
            "MTH111", "COS111", "CSC112", "PHY111", "ENT111"
        ],
        "200 Level": [
            "CSC231", "TMC211", "SEN211", "CSC233",
            "CYB211", "ENT211", "MTH213", "GST211",
            "IFT211", "MTH212"
        ]
    },
    "omega": {
        "100 Level": [
            "MTH122", "TMC121", "COS121", "ENT121",
            "CSC124", "CSC122", "CSC125", "PHY129",
            "PHY121", "GST123"
        ],
        "200 Level": [
            "TMC221", "IFT222", "DTS224", "ENT221",
            "PHY122(CO)", "COS221", "CSC241",
            "INS224", "CSC242"
        ]
    }
}

def show_courses(semester, level):
    print(f"\n{semester.upper()} SEMESTER - {level}")
    print("-" * 35)

    for course in courses[semester][level]:
        print(f"- {course}")

def answer_question(question):
    question = question.upper().strip()

    if question == "EXIT":
        print("Bot: Goodbye! Good luck with your studies.")
        return False

    if question == "HELP":
        print("""
Bot: Here are some things you can ask me:

1. What is CSC231?
2. Alpha 100
3. Alpha 200
4. Omega 100
5. Omega 200
6. List all courses
7. Exit
""")
        return True

    if question == "ALPHA 100":
        show_courses("alpha", "100 Level")
        return True

    if question == "ALPHA 200":
        show_courses("alpha", "200 Level")
        return True

    if question == "OMEGA 100":
        show_courses("omega", "100 Level")
        return True

    if question == "OMEGA 200":
        show_courses("omega", "200 Level")
        return True

    if question == "LIST ALL COURSES":
        for semester in courses:
            for level in courses[semester]:
                show_courses(semester, level)
        return True

    for semester in courses:
        for level in courses[semester]:
            for code in courses[semester][level]:
                if code in question:
                    print(f"\nBot: {code}")
                    print(f"Level: {level}")
                    print(f"Semester: {semester.title()}")
                    print("Course description: Official course details will be added soon.")
                    return True

    print("Bot: Sorry, I don't recognize that course yet.")
    print("Type HELP to see what I can do.")

    return True


print("=" * 45)
print("WELCOME TO COVENANT UNIVERSITY COURSE BOT")
print("=" * 45)
print("Your academic assistant for CCODEL Computer Science.")
print("Type HELP to see available commands.")
print("Type EXIT to close the chatbot.")

while True:
    question = input("\nYou: ")

    if not answer_question(question):
        break
