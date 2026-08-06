import requests


def get_pokemon(name: str) -> dict:
    response = requests.get(f"https://pokeapi.co/api/v2/pokemon/{name.lower()}", timeout=10)
    response.raise_for_status()
    return response.json()


if __name__ == "__main__":
    pokemon = input("Pokémon name: ").strip()
    try:
        data = get_pokemon(pokemon)
        print(f"Name: {data['name'].title()}")
        print(f"ID: {data['id']}")
        print("Types:", ", ".join(item['type']['name'] for item in data['types']))
    except requests.exceptions.HTTPError:
        print("Pokémon not found.")
    except requests.exceptions.RequestException as error:
        print(f"Request failed: {error}")
