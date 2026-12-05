import json
import re
from main import CSV_STUDENTS_LIST, JSON_STUDENTS_LIST
from data import save_student, load_list_student, import_csv


def list_student_failed():
    print('*'*40)
    print('LIST FAILED STUDENT')
    students_list = load_list_student(JSON_STUDENTS_LIST)

    for student in students_list:
        if student["spanish_grade"] < 60 or student["english_grade"] < 60 or student["social_grade"] < 60 or student["science_grade"] < 60:
            print(f'\tName: {student["name"].capitalize()} {student["last_name"].capitalize()}')
            print(f'\tSection {student["section"]}')
            if student["spanish_grade"] < 60:
                print(f'\t\tSpanish: {student["spanish_grade"]}')
  
            if student["english_grade"] < 60:
                print(f'\t\tSpanish: {student["english_grade"]}')

            if student["social_grade"] < 60:
                print(f'\t\tSpanish: {student["social_grade"]}')

            if student["science_grade"] <60:
                print(f'\t\tSpanish: {student["science_grade"]}')
        else:
            student_failed = False

    if not student_failed:
        print('\tNo student has any failed subjects.')

def delete_student():
    print('*'*40)
    print('DELETED STUDENT')
    students_list = load_list_student(JSON_STUDENTS_LIST)

    name = input('Student Name: ')
    name = name.lower()
    is_name = is_valid_name(name)
    while True:
        if not is_name:
            name = input('You must enter a valid name. Student Name: ') 
            name = name.lower()
            is_name = is_valid_name(name)
        else:
            break

    last_name = input('Student Last name: ')
    last_name = last_name.lower()
    is_last_name = is_valid_name(last_name)
    while True:
        if not is_last_name:
            last_name = input('You must enter a valid last name. Student Last Name: ')
            last_name = last_name.lower() 
            is_last_name = is_valid_name(last_name)
        else:
            break

    section = input('Student Section (Ej 10A): ')
    section = section.lower()
    is_section = is_valid_section(section)
    while True:
        if not is_section:
            section = input('You must enter a valid section. Student Section (Ej 10A): ') 
            section = section.lower()
            is_section = is_valid_section(section)
        else:
            break

    student_exit = student_exists(name, last_name, section)
    
    if student_exit[0]:
        option = input(f"Are you sure you want to delete the student {name.capitalize()} {last_name.capitalize()} in section {section.upper()}? (Y/N): ")
        if option.lower() == 'y':
            del students_list[student_exit[1]]
            with open(JSON_STUDENTS_LIST, "w", encoding="utf-8") as file:
                json.dump(students_list, file, indent = 4)
            print(f"\tThe student {name.capitalize()} {last_name.capitalize()} in section {section.upper()} has been deleted successfully.")
    else:
        raise ValueError("The student does not exist")


def average_grade_students(path):
    average_total = 0
    print('*'*40)
    print('AVERAGE GRADE')
    list_student = load_list_student(path)
    for student in list_student:
        average = (float(student["spanish_grade"]) + float(student["english_grade"]) + float(student["social_grade"]) + float(student["science_grade"]))/4
        print(f"\t{student["name"].capitalize()} {student["last_name"].capitalize()} - Grade average {average}")
        average_total += average
    print('-'*40)
    print(f"\tAverage grade for all students: {average_total/len(list_student):.2f}")
    print('-'*40)

def list_best_students(path):
    list_students_averages = []
    dict_student_average ={}
    print('*'*40)
    print('LIST BEST STUDENTS')
    list_student = load_list_student(path)
    for student in list_student:
        average = (float(student["spanish_grade"]) + float(student["english_grade"]) + float(student["social_grade"]) + float(student["science_grade"]))/4
        dict_student_average["name"] = f"{student["name"].capitalize()} {student["last_name"].capitalize()}"
        dict_student_average["average"] = average
        list_students_averages.append(dict_student_average.copy())

    newlist = sorted(list_students_averages, key=lambda d: d['average'], reverse=True)

    if len(newlist) < 3:
        for i in range(len(newlist)):
            print(f"\tStudent No: {i+1} - {newlist[i]["name"]} Average: {newlist[i]["average"]}")
    else:
        for i in range(3):
            print(f"\tStudent No: {i+1} - {newlist[i]["name"]} Average: {newlist[i]["average"]}")


def list_all_student(path):
    print('*'*40)
    print('LIST ALL STUDENT')
    list_all_student = load_list_student(path)
    for student in list_all_student:
        print('*'*40)
        print(f"\tName: {student["name"].capitalize()} {student["last_name"].capitalize()}")
        print(f"\tSection: {student["section"]}")
        print(f"\tSpanish: {student["spanish_grade"]}")
        print(f"\tEnglish: {student["english_grade"]}")
        print(f"\tSocial: {student["social_grade"]}")
        print(f"\tScience: {student["science_grade"]}")

def is_valid_note(note):
    try:
        float(note)
        if 0 <= float(note) <= 100:
            return True
        else:
            return False
    except (ValueError):
        return False

def is_valid_section(section):
    pattern =  r'^\d{2}[A-Fa-f]$'
    if re.match(pattern, section):
        return True
    else:
        return False

def is_valid_name(str):
    if not str.strip():
        return False
    elif len(str.strip()) < 3:
        return False
    elif not str.strip().isalpha(): 
        return False
    else:
        return True

def student_exists(name, last_name, section):
    position = 0
    student_list = load_list_student(JSON_STUDENTS_LIST)

    for index, student in enumerate(student_list):
        if student["name"] == name and student["last_name"] == last_name and student["section"] == section:
            position = index
            exists = True
            break
        else:
            exists = False
    
    return exists, position

def register_student():
    student = {}
    print('-'*40)
    print('*'*40)
    print('STUDENT REGISTRATION')
    name = input('Student Name: ')
    name = name.lower()
    is_name = is_valid_name(name)
    while True:
        if not is_name:
            name = input('You must enter a valid name. Student Name: ') 
            name = name.lower()
            is_name = is_valid_name(name)
        else:
            break

    last_name = input('Student Last name: ')
    last_name = last_name.lower()
    is_last_name = is_valid_name(last_name)
    while True:
        if not is_last_name:
            last_name = input('You must enter a valid last name. Student Last Name: ')
            last_name = last_name.lower() 
            is_last_name = is_valid_name(last_name)
        else:
            break

    section = input('Student Section (Ej 10A): ')
    section = section.lower()
    is_section = is_valid_section(section)
    while True:
        if not is_section:
            section = input('You must enter a valid section. Student Section (Ej 10A): ') 
            section = section.lower()
            is_section = is_valid_section(section)
        else:
            break

    student_exit = student_exists(name, last_name, section)
    if student_exit[0]:
        raise ValueError("The student already exists")

    spanish_grade = input('Spanish grade: ')
    is_note = is_valid_note(spanish_grade)
    while True:
        if not is_note:
            spanish_grade = input('You must enter a valid note. Spanish grade: ') 
            is_note = is_valid_note(spanish_grade)
        else:
            break

    english_grade = input('English grade : ')
    is_note = is_valid_note(english_grade)
    while True:
        if not is_note:
            english_grade = input('You must enter a valid note. English grade: ') 
            is_note = is_valid_note(english_grade)
        else:
            break

    social_grade = input('Social grade : ')
    is_note = is_valid_note(social_grade)    
    while True:
        if not is_note:
            social_grade = input('You must enter a valid note. Social grade: ') 
            is_note = is_valid_note(social_grade)
        else:
            break

    science_grade = input('Science grade : ')
    is_note = is_valid_note(science_grade)  
    while True:
        if not is_note:
            science_grade = input('You must enter a valid note. Science grade: ') 
            is_note = is_valid_note(science_grade)
        else:
            break    
    
    student["name"] = name
    student["last_name"] = last_name
    student["section"] = section
    student["spanish_grade"] = float(spanish_grade)
    student["english_grade"] = float(english_grade)
    student["social_grade"] = float(social_grade)
    student["science_grade"] = float(science_grade)

    save_student(JSON_STUDENTS_LIST, student)

