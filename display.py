def show_page(data, page, max_page):
    print(f"\n--- Page {page} of {max_page} ---")
    for i, item in enumerate(data["results"], start=1):
        print(f"{i:>2}. {item['name'].title()}")


def show_pokemon(pokemon):
    print(f"\n#{pokemon.id} {pokemon.name.title()}")
    print(f"Height: {pokemon.height_m} m")
    print(f"Weight: {pokemon.weight_kg} kg")
    print(f"Types:  {', '.join(pokemon.types) or 'unknown'}")
    for stat, value in pokemon.stats.items():
        print(f"  {stat}: {value}")


def show_menu():
    print("\n[n] next  [p] previous  [g] go to page  [s] search by name  [v] view pokemon data  [q] quit")