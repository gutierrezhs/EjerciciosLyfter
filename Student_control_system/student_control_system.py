import re
import json
import csv
import os

CSV_STUDENTS_LIST = 'C:/Carpeta_Principal/Cursos/Lyfter_Usuario_A_Desarrollador/EjerciciosLyfter/Python_Basics/Student_control_system/students_list.csv'
JSON_STUDENTS_LIST = 'C:/Carpeta_Principal/Cursos/Lyfter_Usuario_A_Desarrollador/EjerciciosLyfter/Python_Basics/Student_control_system/student_list.json'

def save_student(path, data):
    route = os.path.exists(path)  
    try: 
        if route:
            with open(path, "r", encoding="utf-8") as file:
                list_student = json.load(file)
                list_student.append(data)
        
            with open(path, "w", encoding="utf-8") as file:
             json.dump(list_student, file, indent = 4)
        else:
            list_student = []
            list_student.append(data)
            with open(path, "w", encoding="utf-8") as file:
                json.dump(list_student, file, indent = 4)
    except FileNotFoundError:
        raise FileNotFoundError("\tAn error has occurred; the file does not exist.")

    print('\n\n')
    print('The record was saved successfully.')

def load_list_student(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            list_student = json.load(file)

        return(list_student)
    except FileNotFoundError:
        raise FileNotFoundError("\tAn error has occurred; the file does not exist.")
      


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

def import_csv():
    students_list = []
    print('*'*40)
    print('IMPORT CSV')
    try:
        with open(CSV_STUDENTS_LIST, 'r', encoding='utf-8') as file:
            data = csv.DictReader(file)
            if os.stat(CSV_STUDENTS_LIST).st_size == 0:
                print('\tThe file to be imported is empty.')
            else:
                for fila in data:
                    fila["spanish_grade"] = int(fila["spanish_grade"]) 
                    fila["english_grade"] = int(fila["english_grade"]) 
                    fila["social_grade"] = int(fila["social_grade"]) 
                    fila["science_grade"] = int(fila["science_grade"]) 
                    students_list.append(fila)

        with open(JSON_STUDENTS_LIST, 'w', encoding='utf-8') as file:
            json.dump(students_list, file, indent=4)

        print('-'*40)
        print('\n\tThe file has been imported successfully.')
            
    except FileNotFoundError:
        print("\tAn error has occurred; the file does not exist.")


def export_csv(path):
    print('*'*40)
    print('EXPORT CSV')

    list_student = load_list_student(path)

    with open (CSV_STUDENTS_LIST, 'w', encoding='utf-8', newline='') as file:
        headers = list_student[0].keys()
        writer = csv.DictWriter(file, fieldnames=headers)
        writer.writeheader()       
        writer.writerows(list_student)

    print("\tThe list of students was exported successfully.")


def average_grade_students(path):
    print('*'*40)
    print('AVERAGE GRADE')
    list_student = load_list_student(path)
    for student in list_student:
        average = (float(student["spanish_grade"]) + float(student["english_grade"]) + float(student["social_grade"]) + float(student["science_grade"]))/4
        print(f"\t{student["name"].capitalize()} {student["last_name"].capitalize()} - Grade average {average}")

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
    student["spanish_grade"] = int(spanish_grade)
    student["english_grade"] = int(english_grade)
    student["social_grade"] = int(social_grade)
    student["science_grade"] = int(science_grade)

    save_student(JSON_STUDENTS_LIST, student)


def menu():
    option = 'x'
    another_student = True   
    while option:
        try:   
            print('*' * 40)
            print('STUDENT CONTROL SYSTEM')
            print('*' * 40)
            while another_student:
                print('1.- Register a student')
                print('2.- Information for all students')
                print('3.- Top 3 students with the best average grade')
                print('4.- Average grade for each student')
                print('5.- Export CSV file')
                print('6.- Import CSV file')
                print('7.- Delete a student')
                print('8.- View students who failed')
                print('0.- Exit')
                print('*' * 40)    
                option = input('Select an option: ')   
                print('*' * 40)   

                match(option):
                    case '1':
                        register_student()
                        break
                    case '2':
                        list_all_student(JSON_STUDENTS_LIST) 
                        break
                    case '3':
                        list_best_students(JSON_STUDENTS_LIST)
                        break
                    case '4':
                        average_grade_students(JSON_STUDENTS_LIST)
                        break
                    case '5':
                        export_csv(JSON_STUDENTS_LIST)
                        break
                    case '6':
                        import_csv()
                        break
                    case '7':
                        delete_student()
                        break
                    case '8':
                        list_student_failed()
                        break
                    case '0':
                        exit()
        except ValueError as ex:
            print("-"*40)
            print(f"\t{ex}")
            print("-"*40)
        except FileNotFoundError as ex:
            print("-"*40)
            print(f"\t{ex}")
            print("-"*40)


def main():
    menu()



if __name__ == '__main__':
    main()