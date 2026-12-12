import csv
import os

CSV_STUDENTS_LIST = 'students_list.csv'

class Student:
    def __init__(self, name, last_name, section, spanish_grade, english_grade, social_grade, science_grade):
        self.name = name
        self.last_name = last_name
        self.section = section
        self.spanish_grade = spanish_grade
        self.english_grade = english_grade
        self.social_grade = social_grade
        self.science_grade = science_grade

#Case 6: Import to CSV files     
def import_csv(students_list):
    student = []
    print('*'*40)
    print('IMPORT CSV')
    try:
        with open(CSV_STUDENTS_LIST, 'r', encoding='utf-8') as file:
            data = csv.DictReader(file)
            if os.stat(CSV_STUDENTS_LIST).st_size == 0:
                print('\tThe file to be imported is empty.')
            else:
                students_list.clear()
                for row in data: 
                    student = Student(
                        name = row['name'], 
                        last_name = row['last_name'], 
                        section = row['section'], 
                        spanish_grade = float(row['spanish_grade']), 
                        english_grade = float(row['english_grade']), 
                        social_grade = float(row['social_grade']), 
                        science_grade = float(row['science_grade']),
                        )                 
                  
                    students_list.append(student)

        print('-'*40)
        print('\n\tThe file has been imported successfully.')
            
    except FileNotFoundError:
        print("\tAn error has occurred; the file does not exist.")

#Case 5: Export to CSV files
def export_csv(students_list):
    print('*'*40)
    print('EXPORT CSV')

    if not students_list:
        raise ValueError('\tThe record is empty. There are no students to export.')

    #We convert each object into a dictionary using vars().
    rows = [vars(student) for student in students_list]

    with open (CSV_STUDENTS_LIST, 'w', encoding='utf-8', newline='') as file:
        headers = rows[0].keys()
        writer = csv.DictWriter(file, fieldnames=headers)
        writer.writeheader()       
        writer.writerows(rows)

    print("\tThe list of students was exported successfully.")
