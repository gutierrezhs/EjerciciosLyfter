import menu
students_list = [
    {
        "name": "juan",
        "last_name": "perez",
        "section": "12a",
        "spanish_grade": 90.0,
        "english_grade": 90.0,
        "social_grade": 90.0,
        "science_grade": 90.0
    },
    {
        "name": "isabel",
        "last_name": "ruiz",
        "section": "12d",
        "spanish_grade": 80.0,
        "english_grade": 80.0,
        "social_grade": 80.0,
        "science_grade": 80.0
    }
]

def main():
    menu.menu(students_list)

if __name__ == '__main__':
    main()