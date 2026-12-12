import re

class Student:
    def __init__(self, name, last_name, section, spanish_grade, english_grade, social_grade, science_grade):
        self.name = name
        self.last_name = last_name
        self.section = section
        self.spanish_grade = spanish_grade
        self.english_grade = english_grade
        self.social_grade = social_grade
        self.science_grade = science_grade






#Case 1: Registration of new students
def register_student(students_list):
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

    student_exit = student_exists(name, last_name, section, students_list)
    if student_exit[0]:
        raise ValueError("The student already exists")

    spanish_grade = input('Spanish grade: ')
    spanish_grade = float(spanish_grade)
    is_note = is_valid_note(spanish_grade)
    while True:
        if not is_note:
            spanish_grade = input('You must enter a valid note. Spanish grade: ') 
            spanish_grade = float(spanish_grade)
            is_note = is_valid_note(spanish_grade)
        else:
            break

    english_grade = input('English grade : ')
    english_grade = float(english_grade)
    is_note = is_valid_note(english_grade)
    while True:
        if not is_note:
            english_grade = input('You must enter a valid note. English grade: ') 
            english_grade = float(english_grade)
            is_note = is_valid_note(english_grade)
        else:
            break

    social_grade = input('Social grade : ')
    social_grade = float(social_grade)
    is_note = is_valid_note(social_grade)    
    while True:
        if not is_note:
            social_grade = input('You must enter a valid note. Social grade: ') 
            social_grade = float(social_grade)
            is_note = is_valid_note(social_grade)
        else:
            break

    science_grade = input('Science grade : ')
    science_grade = float(science_grade)
    is_note = is_valid_note(science_grade)  
    while True:
        if not is_note:
            science_grade = input('You must enter a valid note. Science grade: ') 
            science_grade = float(science_grade)
            is_note = is_valid_note(science_grade)
        else:
            break  


    student = Student(name, last_name, section, spanish_grade, english_grade, social_grade, science_grade)


    students_list.append(student) 


#Case 2: List of all students
def list_all_student(students_list):
    print('*'*40)
    print('LIST ALL STUDENT')

    if not students_list:
        raise ValueError('\tThere are no students registered.')
    else:
        for student in students_list:
            print('*'*40)
            print(f"\tName: {student.name.capitalize()} {student.last_name.capitalize()}")
            print(f"\tSection: {student.section}")
            print(f"\tSpanish: {student.spanish_grade}")
            print(f"\tEnglish: {student.english_grade}")
            print(f"\tSocial: {student.social_grade}")
            print(f"\tScience: {student.science_grade}")



#Case 3: List of the best students
def list_best_students(students_list):
    list_students_averages = []
    student_average = {}
    print('*'*40)
    print('LIST BEST STUDENTS')

    if not students_list:
        raise ValueError('\tThere are no students registered.')
    else:
        for student in students_list:
            average = (float(student.spanish_grade) + float(student.english_grade) + float(student.social_grade) + float(student.science_grade))/4
            student_average["name"] = f"{student.name} {student.last_name}"
            student_average["average"] = average
            list_students_averages.append(student_average.copy())

    newlist = sorted(list_students_averages, key=lambda d: d['average'], reverse=True)

    if len(newlist) < 3:
        for i in range(len(newlist)):
            print(f"\tStudent No: {i+1} - {newlist[i]["name"]} Average: {newlist[i]["average"]}")
    else:
        for i in range(3):
            print(f"\tStudent No: {i+1} - {newlist[i]["name"]} Average: {newlist[i]["average"]}")


#Case 4: List of student grade averages
def average_grade_students(students_list):
    average_total = 0
    print('*'*40)
    print('AVERAGE GRADE')

    if not students_list:
        raise ValueError('\tThere are no students registered.')
    else:
        for student in students_list:
            average = (float(student.spanish_grade) + float(student.english_grade) + float(student.social_grade) + float(student.science_grade))/4
            print(f"\t{student.name.capitalize()} {student.last_name.capitalize()} - Grade average {average}")
            average_total += average

    print('-'*40)
    print(f"\tAverage grade for all students: {average_total/len(students_list):.2f}")
    print('-'*40)


#Case 7: Remove a student from the register
def delete_student(students_list):
    print('*'*40)
    print('DELETED STUDENT')

    if not students_list:
        raise ValueError('\tThere are no students registered.')
    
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

    student_exit = student_exists(name, last_name, section, students_list)
    
    if student_exit[0]:
        option = input(f"Are you sure you want to delete the student {name.capitalize()} {last_name.capitalize()} in section {section.upper()}? (Y/N): ")
        if option.lower() == 'y':
            students_list.pop(student_exit[1])
            print(f"\tThe student {name.capitalize()} {last_name.capitalize()} in section {section.upper()} has been deleted successfully.")
    else:
        raise ValueError("The student does not exist")


#Case 8: List of students who failed
def list_student_failed(students_list):
    student_failed = False
    print('*'*40)
    print('LIST FAILED STUDENT')

    if not students_list:
        raise ValueError('\tThere are no students registered.')

    for student in students_list:
        if student.spanish_grade < 60 or student.english_grade < 60 or student.social_grade < 60 or student.science_grade < 60:
            print(f'\tName: {student.name.capitalize()} {student.last_name.capitalize()}')
            print(f'\tSection {student.section}')
            if student.spanish_grade < 60:
                print(f'\t\tSpanish: {student.spanish_grade}')
  
            if student.english_grade < 60:
                print(f'\t\tEnglish: {student.english_grade}')

            if student.social_grade < 60:
                print(f'\t\tSocial: {student.social_grade}')

            if student.science_grade <60:
                print(f'\t\tScience: {student.science_grade}')
            student_failed = True
       

    if not student_failed:
        print('\tNo student has any failed subjects.')


#Validate grades
def is_valid_note(note):
    try:
        float(note)
        if 0 <= float(note) <= 100:
            return True
        else:
            return False
    except (ValueError):
        return False

#Validate section
def is_valid_section(section):
    pattern =  r'^\d{2}[A-Fa-f]$'
    if re.match(pattern, section):
        return True
    else:
        return False


#Validate name and last name
def is_valid_name(str):
    if not str.strip():
        return False
    elif len(str.strip()) < 3:
        return False
    elif not str.strip().isalpha(): 
        return False
    else:
        return True


#Validate whether the student exists
def student_exists(name, last_name, section, students_list):
    position = 0

    if students_list == []:
        return False, 0
    else:
        for index, student in enumerate(students_list):
            if student.name == name and student.last_name == last_name and student.section == section:
                position = index
                exists = True
                break
            else:
                exists = False
    
        return exists, position

