class Display:
    def __init__(self, width=40):
        self.width = width

    def _line(self, char="-"):
        print(char * self.width)

    def _header(self, title):
        self._line("=")
        print(title.center(self.width))
        self._line("=")

    def show_menu(self):
        print()
        print("[n] next page   [p] previous page")
        print("[s] search      [v] view a pokemon")
        print("[q] quit")

    def show_page(self, results, offset=0, limit=20):
        page_number = offset // limit + 1
        self._header(f"Page {page_number}")
        if not results:
            print("No pokemon on this page.")
            return
        for i, entry in enumerate(results, start=offset + 1):
            print(f"{i:>4}. {entry['name'].title()}")

    def show_search_results(self, names, query):
        self._header(f"Search: '{query}'")
        if not names:
            print("No matches found.")
            return
        for name in names:
            print(f"  - {name.title()}")

    def show_pokemon(self, pokemon):
        self._header(f"#{pokemon.id} {pokemon.name.title()}")
        print(f"Types: {', '.join(t.title() for t in pokemon.types)}")
        print(f"HP:    {pokemon.hp}")
        self._line()

    def show_error(self, message):
        print(f"[!] {message}")

    def show_message(self, message):
        print(message)

    def goodbye(self):
        print("Goodbye!")