#importing module JSON
import json
import re

def save_pokemon(pokemon):
    try:
        with open("pokemon.json", "r", encoding="utf-8") as file:
            list_pokemon = json.load(file)

            list_pokemon.append(pokemon)

        with open("pokemon.json", "w", encoding="utf-8") as file:
            json.dump(list_pokemon, file, indent = 4)
    except FileNotFoundError:
        print("\tERROR: El archivo no existe")
        print("\tNo se pudo guardar la información")
    except json.decoder.JSONDecodeError:
        print("\tERROR: Con el archivo, no tiene formato JSON")
        print("\tNo se pudo guardar la información")


def validate(data, type_data):
    if type_data == 'string':
        if not data or data == ' ':
            return False
        if bool(re.search(r"\d", data)):
            return False
        else:
            return True

    if type_data == 'string1':
        if not data or data == ' ':
            return True
        if bool(re.search(r"\d", data)):
            return False
        else:
            return True
    
    if type_data == 'number':
        try:
            data = int(data)
            if data < 0 or data > 100:
                return False
            else:
                return True
        except ValueError:
            return False

    if type_data == 'number1':
        try:
            data = int(data)
            if data <= 0:
                return False
            else:
                return True
        except ValueError:
            return False
    
    if type_data == 'number2':
        try:
            data = float(data)
            if data <= 0:
                return False
            else:
                return True
        except ValueError:
            return False            


        
def register_pokemon():
    i = 0
    option = 0
    pokemon = {}
    skills = []
    stats = {}

    name = input('Pokemon name: ')
    validate_data = validate(name, 'string')
    while not validate_data:
        name = input('\tEnter a valid value. Pokemon name: ')
        validate_data = validate(name, 'string')
    
    type_pokemon = input('Pokemon Type: ')
    validate_data = validate(type_pokemon, 'string')
    while not validate_data:
        type_pokemon = input('\tEnter a valid value. Pokemon type: ')
        validate_data = validate(type_pokemon, 'string')

    level = input('Pokemon Level: ')
    validate_data = validate(level, 'number')
    while not validate_data:
        level = input('\tYou must enter a valid value between 1 and 100. Pokemon level: ')
        validate_data = validate(level, 'number')

    weight_kg = input('Pokemon Weight: ')
    validate_data = validate(weight_kg, 'number2')
    while not validate_data:
        weight_kg = input('\tYou must enter a value. Pokemon weight: ')
        validate_data = validate(weight_kg, 'number2')

    is_shiny = (input('Pokemon Shine (1 Yes, 0 No): '))
    while True:
        if is_shiny not in ['0', '1']:
            is_shiny = input("\tYou must enter a value ['0' or '1']. Pokemon Shine (1 Yes, 0 No): ")        
        else:
            if is_shiny == '1':
                is_shiny = True
            else:
                is_shiny = False
            break
    
    held_item = input('Pokemon Held Item: ')
    validate_data = validate(held_item, 'string1')
    while not validate_data:
        held_item = input('\tEnter a valid value. Pokemon Held Item: ')
        validate_data = validate(held_item, 'string1')

    if held_item == '' or held_item == ' ':
        held_item = None
    
    while True:
        skill = input('Pokemon Skills: ') 
        validate_data = validate(skill, 'string')
        while not validate_data:
            skill = input('\tEnter a valid value. Pokemon Skills: ')
            validate_data = validate(skill, 'string')

        skills.append(skill)
        option = input('\tThis Pokemon have other skill? (1 Yes, 0 No): ')
        if option == '1':
            i += 1
        else:
            option = input('\tAre you sure? Does this Pokémon have no abilities? (1 Yes, 0 No):')
            if option == '1':
                continue
            else:
                break
    
    hp = input('Pokemon Health Point: ')
    validate_data = validate(hp, 'number1')
    while not validate_data:
        hp = input('\tEnter a valid value. Pokemon Health Point: ')
        validate_data = validate(hp, 'number1')

    attack = input('Pokemon Attack: ')
    validate_data = validate(attack, 'number1')
    while not validate_data:
        attack = input('\tEnter a valid value. Pokemon Attack: ')
        validate_data = validate(attack, 'number1')

    defense = input('Pokemon Defense: ')
    validate_data = validate(defense, 'number1')
    while not validate_data:
        defense = input('\tEnter a valid value. Pokemon Defense: ')
        validate_data = validate(defense, 'number1')

    sp_attack = input('Pokemon Special Attack: ')
    validate_data = validate(sp_attack, 'number1')
    while not validate_data:
        sp_attack = input('\tEnter a valid value. Pokemon Special Attack: ')
        validate_data = validate(sp_attack, 'number1')

    sp_defense = input('Pokemon Special Defense: ')
    validate_data = validate(sp_defense, 'number1')
    while not validate_data:
        sp_defense = input('\tEnter a valid value. Pokemon Special Defense: ')
        validate_data = validate(sp_defense, 'number1')

    speed = input('Pokemon Speed: ')
    validate_data = validate(speed, 'number1')
    while not validate_data:
        speed = input('\tEnter a valid value. Pokemon Speed: ')
        validate_data = validate(speed, 'number1')

    stats["hp"] = int(hp)
    stats["attack"] = int(attack)
    stats["defense"] = int(defense)
    stats["sp_attack"] = int(sp_attack)
    stats["sp_defense"] = int(sp_defense)
    stats["speed"] = int(speed)

    pokemon["name"] = name
    pokemon["type"] = type_pokemon
    pokemon["level"] = int(level)
    pokemon["weight_kg"] = float(weight_kg)
    pokemon["is_shiny"] = is_shiny
    pokemon["held_item"] = held_item
    pokemon["skills"] = skills
    pokemon["stats"] = stats

    return pokemon


def conversion_to_json(data):
    dict_pokemon = json.loads(data)
    return dict_pokemon


def main():
    pokemon = register_pokemon()
    save_pokemon(pokemon)
    

if __name__ == '__main__':
    main()