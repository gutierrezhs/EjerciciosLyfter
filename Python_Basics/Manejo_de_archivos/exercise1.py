def write_file(content):
    with open('listaOrdenada.txt', 'w', encoding = 'utf-8') as file:
        file.write(content) 


def order_list(list_songs):
    n = len(list_songs)
    new_list = list(list_songs)
    for i in range(n):
        for j in range(0, n - i - 1):
            if new_list[j] > new_list[j + 1]:
                new_list[j], new_list[j + 1]  = new_list[j + 1], new_list[j]
    return new_list


def read_file():
    content = ''
    try:
        with open('listaDeCanciones.txt', 'r', encoding = 'utf-8') as file:
            lines = file.readlines()
    
            sorted_song_list = order_list(lines)
            
            for number, line in enumerate(sorted_song_list, start=1):
                    content += line
                

            write_file(content)
    except FileNotFoundError:
        raise FileNotFoundError('El archivo no existe')


def main():
    read_file()


if __name__ == '__main__':
    try:
        main()
    except FileNotFoundError as ex:
        print(ex)