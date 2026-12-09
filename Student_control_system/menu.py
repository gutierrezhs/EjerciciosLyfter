from main import JSON_STUDENTS_LIST
from action import register_student, list_all_student, list_best_students, average_grade_students, delete_student, list_student_failed
from data import export_csv, import_csv

from main import JSON_STUDENTS_LIST
def menu(JSON_STUDENTS_LIST):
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
                    case _:
                        print('\tThe option is not valid. Please try again.')
        except ValueError as ex:
            print("-"*40)
            print(f"\t{ex}")
            print("-"*40)
        except FileNotFoundError as ex:
            print("-"*40)
            print(f"\t{ex}")
            print("-"*40)
