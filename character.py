"""
Character class for storing character data,
save data to file and load data from file.

Julia Kaczmarek 31/03/2026
"""
import json

from rich.align import Align
from rich.table import Table


class Character:
    """
    A class to hold and display character information.
    Saves to and loads from json.
    """
    # I believe in this case more than 7 instance attributes are fine, therefore disabling pylint:
    # pylint: disable=too-many-instance-attributes
    def __init__(self) -> None:
        self.name = None
        self.alignment = None
        self.race = None
        self.character_class = None
        self.speed = None
        self.hit_die = None
        self.ability_scores = {
                            "Strength":0, 
                            "Dexterity":0, 
                            "Consitution":0,
                            "Intelligence": 0,
                            "Wisdom":0,
                            "Charisma": 0
                            }
        self.traits = []
        self.proficiencies = []
        self.languages = []
        self.backstory = None
        self.equipment = []

    def _unpack_ability_scores(self) -> str:
        """Returns the ability score dictionary as a formatted string for easy printing."""
        return "\n".join([f"{k}: {v}" for k,v in self.ability_scores.items()])

    def _return_dict_of_attr(self, to_print=False) -> dict:
        """
        Returns terminal-friendly character attributes if to_print is True,
        otherwise returns nested dictionary.
        """
        return {
                "Name": self.name, 
                "Alignment": self.alignment,
                "Race": self.race, 
                "Class": self.character_class, 
                "Speed": self.speed,
                "Hit Die": self.hit_die,
                "Ability Scores": self._unpack_ability_scores(), 
                "Traits": "\n".join(self.traits),
                "Proficiencies\n(+2 on rolls)": "\n".join(self.proficiencies),
                "Languages": "\n".join(self.languages),
                "Backstory": self.backstory,
                "Equipment": "\n".join(self.equipment)
                } if to_print else \
                {
                 "name": self.name, 
                 "alignment": self.alignment, 
                 "race": self.race, 
                 "character_class": self.character_class, 
                 "speed": self.speed,
                 "hit_die": self.hit_die,
                 "ability_scores": self.ability_scores, 
                 "traits": self.traits,
                 "proficiencies": self.proficiencies,
                 "languages": self.languages,
                 "backstory": self.backstory,
                 "equipment": self.equipment
                }

    def display_character(self, console) -> None:
        """Prints class attributes in user-friendly format"""
        attributes = self._return_dict_of_attr(to_print=True)

        console.clear()
        # Creating a table with the rich module for better UI
        table = Table(title="Character Sheet", row_styles=["dim", ""])
        table.add_column("ID", style="bright_white")
        table.add_column("Attribute", style="bright_blue")
        table.add_column("Value", style="bright_green", max_width=30)

        i = 1
        for name,attribute in attributes.items():
            if attribute is None or attribute == []:
                table.add_row(str(i), name, "")
            # Print the value if it has been filled in by user
            else:
                table.add_row(str(i), name, attribute)

            i += 1

        table = Align.center(table, vertical="middle")
        console.print(table)

    def save_to_file(self, file_name:str) -> None:
        """Save current character attributes to json file"""
        character_data = self._return_dict_of_attr()
        with open(f'{file_name}.json', 'w', encoding='utf-8') as file:
            json.dump(character_data, file, indent=4)

    def load_from_file(self, file_path:str) -> None:
        """Loads character data from specified json file"""
        with open(file_path, 'r', encoding='utf-8') as file:
            character_data = json.load(file)

        for key, value in character_data.items():
            if hasattr(self, key):
                setattr(self, key, value)
