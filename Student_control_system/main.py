import menu
students_list = [
    {
        "name": "juan",
        "last_name": "perez",
        "section": "12a",
        "spanish_grade": 50.0,
        "english_grade": 50.0,
        "social_grade": 50.0,
        "science_grade": 50.0
    },
    {
        "name": "isabel",
        "last_name": "ruiz",
        "section": "12d",
        "spanish_grade": 50.0,
        "english_grade": 50.0,
        "social_grade": 50.0,
        "science_grade": 50.0
    }
]

def main():
    menu.menu(students_list)

if __name__ == '__main__':
    main()