def count_characters(string, character):
    count = 0
    if len(string) == 0:
        return "The string is empty."
    if len(character) != 1:
        return "Please provide a single character."
    if character == "" or character == " ":
        return "Please provide a character to count."
    for char in string:
        if char == character:
            count += 1
    return count

result = count_characters("Hola mundo bonito", "o")
print(result)