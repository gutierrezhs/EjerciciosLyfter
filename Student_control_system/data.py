import json
import csv
import os
from main import CSV_STUDENTS_LIST, JSON_STUDENTS_LIST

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

