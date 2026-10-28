#How to connect to an API using python
import requests

base_url = "https://pokeapi.co/api/v2/"

print("************ WELCOME TO POKEDEX *************")

def get_pokemon_info(name):
    url = f"{base_url}/pokemon/{name}"
    response = requests.get(url)

    if response.status_code == 200:
        pokemon_data = response.json() #The data stored is usually in an API is in a JSON format
        return pokemon_data
    else:
        print(f"Failed to retrieve data {response.status_code}")

while True:
    print("----- MENU -----")
    print("1.Get Pokemon Info")
    print("2.Exit")
    ch = int(input("Enter your choice: "))

    if ch == 1:
        pokemon_name = input("Enter pokemon name: ").lower()
        pokemon_info = get_pokemon_info(pokemon_name)
        base_exp = pokemon_info['base_experience']
        all_moves = pokemon_info['moves']
        poke_type = pokemon_info['types']
        poke_stats = pokemon_info['stats']
        
        
        if pokemon_info:
            print(f"Name: {pokemon_info['name'].title()}")
            print(f"ID: #{pokemon_info['id']}")
            print(f"Height: {pokemon_info['height']/10} m")
            print(f"Base Experience: {base_exp}")
        
            
            print("Type: ")
            for i in range(len(poke_type)):
                print(f"-- {poke_type[i]['type']['name']}")
            print("\n")
            ch1 = input(f"Do you wanna check out {pokemon_info['name'].title()}'s moves(Y/N): ").lower()
        
            if ch1 == 'y':
                for i in all_moves[:10]:
                    print(f"** {i['move']['name']}")
            ch2 = input(f"Do you want to know {pokemon_info['name'].title()}'s stats?(Y?N) ").lower()
            if ch2 == 'y':
                print("Base Stats")
                for s in poke_stats:
                    stat_name = s["stat"]["name"].replace("-", " ").title()
                    stat_value = s['base_stat']
                    print(f"  -- {stat_name}: {stat_value}")

            
    elif ch == 2:
        print("Thank you for using the Pokedex!!")
        break
    else:
        print("Incorrect choice, try again!")


