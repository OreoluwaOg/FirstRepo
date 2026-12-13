import requests

import display
from client import PokeClient
from models import Pokemon
from paginator import Paginator

import logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')


def run():
    client = PokeClient()
    paginator = Paginator(client)

    while True:
        try:
            display.show_page(paginator.current(), paginator.current_page,
                              paginator.max_page)
        except RuntimeError as error:
            print(f"Could not load the page: {error}")
            return

        display.show_menu()
        choice = input("> ").strip().lower()

        if choice == "n":
            if not paginator.nextPage():
                print("You're on the last page.")
        elif choice == "p":
            if not paginator.prevPage():
                print("You're on the first page.")
        elif choice == "g":
            raw = input("Page number: ").strip()
            if not raw.isdigit() or not paginator.goToPage(int(raw)):
                print(f"Enter a page between 1 and {paginator.max_page}.")
        elif choice == "v":
            name = input("Pokemon name: ").strip()
            try:
                display.show_pokemon(Pokemon.from_json(client.getPokemon(name)))
            except requests.exceptions.HTTPError:
                print(f"No Pokemon called '{name}'.")
            except RuntimeError as error:
                print(f"Could not load that Pokemon: {error}")
        elif choice == "s":
            name = input("Pokemon name: ").strip()
            try:
                pokemon_list = client.getList()
                matches = [p for p in pokemon_list if name.lower() in p[0].lower()]
                if matches:
                    print("\nMatches:")
                    for i, (name, url) in enumerate(matches, start=1):
                        id = url.replace("https://pokeapi.co/api/v2/pokemon/","").replace("/","")
                        print(f"{i:>2}. {name.title()} (ID: {id})")
                else:
                    print(f"No matches found for '{name}'.")
            except RuntimeError as error:
                print(f"Could not search for Pokemon: {error}")
        elif choice == "q":
            print("Goodbye!")
            client.session.close()
            return
        else:
            print("Unknown option.")


if __name__ == "__main__":
    run()