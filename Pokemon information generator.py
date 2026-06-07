import requests


def get_pokemon_info(pokemon_name):
    try:
        url = f"https://pokeapi.co/api/v2/pokemon/{pokemon_name.lower()}"
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()
            print("\n----- Information -----")
            print("Name:", data["name"].title())
            print("Height:", data["height"],"ft")
            print("Weight:", data["weight"],"kg")
            print("Type:")
            for pokemon_type in data["types"]:
                print("-", pokemon_type["type"]["name"].title())
            print()

        else:
            print("Information not found.")
    except requests.exceptions.RequestException:
        print("Check your network connection.")

while True:
    pokemon = input("Enter a Pokémon name or type 'q' to quit  ")
    if pokemon.lower() == "q":
        print("Goodbye!")
        break

    get_pokemon_info(pokemon)