import csv
import os

def save_games_csv(file_path, data):
    route = os.path.isfile(file_path)
    print(route)
    if data:
        with open (file_path, 'a', encoding='utf-8', newline='') as file:
            headers = data[0].keys()
            writer = csv.DictWriter(file, fieldnames=headers)
            if not route or  os.stat(file_path).st_size == 0:
                print(1)
                writer.writeheader()
            
            writer.writerows(data)
     

    else:
        print('No ha ingresado ningun valor')

def register_games():
    option = True
    video_games = []
    dict_pokemon = {}
    number_of_games = 0
  
    while option:
        try:
            number_of_games = int(input('Indique la cantidad de juegos a registrar. Indique un numero entero: '))
            if number_of_games == 0:
                continue
            if (number_of_games).is_integer():
                option = False
        except ValueError:
            print ('Error: Debe regresar un numero entero')

    for game in range(number_of_games):
        print('*' * 40)
        name_pokemon = input(f'Indique el nombre del Juego {game+1}: ')
        genre_pokemon = input('Indique el Genero: ')
        developer_pokemon = input('Quien lo desarrollo?: ')
        esrb_rating_pokemon = input('Indique la calsificacion ESRB: ')

        dict_pokemon["name"] = name_pokemon
        dict_pokemon["genre"] = genre_pokemon
        dict_pokemon["developer"] = developer_pokemon
        dict_pokemon["esrb_rating"] = esrb_rating_pokemon

        video_games.append(dict_pokemon.copy())

    return video_games


def main():
    list_games = register_games()   
    save_games_csv('game_list.csv', list_games)

if __name__ == '__main__':
    main()
