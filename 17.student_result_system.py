# maintaining a student result system with sorting and searching->>>>
# add students (id,name,marks)
# search by id
# sort by marks
# count fail
# find top 5 

students = []      # store each student as [id, name, marks]


def add_student():
    sid = int(input("Enter student ID: "))
    name = input("Enter name: ")
    marks = int(input("Enter marks: "))
    students.append([sid, name, marks])
    print("Student added.\n")


def search_by_id():
    sid = int(input("Enter ID to search: "))
    for s in students:
        if s[0] == sid:
            print("Found:", s, "\n")
            return
    print("Student not found.\n")


def sort_by_marks():
    students.sort(key=lambda x: x[2], reverse=True)
    print("Sorted by marks (highest first):")
    for s in students:
        print(s)
    print()


def count_fail():
    count=0
    for s in students:
        if s[2]<40:
            count+=1
        print("number of failed students=",count)    



def top_5():
    sort_by_marks()
    print("Top 5 students:")
    for s in students[:5]:
        print(s)
    print()


# -----------------------------
# MENU SYSTEM
# -----------------------------

while True:
    print("1. Add Student")
    print("2. Search by ID")
    print("3. Sort by Marks")
    print("4. Count Fail")
    print("5. Top 5 Students")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        add_student()
    elif choice == 2:
        search_by_id()
    elif choice == 3:
        sort_by_marks()
    elif choice == 4:
        count_fail()
    elif choice == 5:
        top_5()
    elif choice == 6:
        break
    else:
        print("Invalid choice\n")
