import csv
import os

CSV_STUDENTS_LIST = 'students_list.csv'
  

#Case 6: Import to CSV files     
def import_csv(students_list):
    print('*'*40)
    print('IMPORT CSV')
    if not students_list:
        raise ValueError('\tThere are no students registered.')
    try:
        with open(CSV_STUDENTS_LIST, 'r', encoding='utf-8') as file:
            data = csv.DictReader(file)
            if os.stat(CSV_STUDENTS_LIST).st_size == 0:
                print('\tThe file to be imported is empty.')
            else:
                for row in data:
                    row["spanish_grade"] = float(row["spanish_grade"]) 
                    row["english_grade"] = float(row["english_grade"]) 
                    row["social_grade"] = float(row["social_grade"]) 
                    row["science_grade"] = float(row["science_grade"]) 
                    students_list.append(row)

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

    with open (CSV_STUDENTS_LIST, 'w', encoding='utf-8', newline='') as file:
        headers = students_list[0].keys()
        writer = csv.DictWriter(file, fieldnames=headers)
        writer.writeheader()       
        writer.writerows(students_list)

    print("\tThe list of students was exported successfully.")

