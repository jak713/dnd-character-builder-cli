"""
This file contains the main character creation loop and visualisation functions.
Julia Kaczmarek 04/04/2026
"""
from rich.console import Console
from rich.table import Table
from rich.align import Align
from rich.prompt import Prompt, Confirm
from character import Character
from ability_score_calculator import AbilityScoreCalculator
from get_data import get_ability_data, get_skills_descriptions, \
    get_classes_data, get_races_data, get_traits_data, get_alignment_data

ABILITY_DATA = get_ability_data()
SKILLS_DATA = get_skills_descriptions()
CLASSES_DATA = get_classes_data()
RACES_DATA = get_races_data()
TRAITS_DATA = get_traits_data()
ALIGNMENT_DATA = get_alignment_data()

def display_ability_data(ability_data:dict, console) -> None:
    """
    Create a table based on ability data from the API. Print to terminal. 
    """
    ability_table = Table(title="Information on Abilities", row_styles=["dim", ""])
    ability_table.add_column("Ability", style="bright_red")
    ability_table.add_column("Description", style="blue", max_width=40)
    ability_table.add_column("Skills", style="green")

    for ability, details in ability_data.items():
        if ability == 'con':
            ability_table.add_row(ability.title(), details['desc'][0], "---")
        else:
            ability_table.add_row(ability.title(), details['desc'][0],
                    "\n".join([skill['name'] for skill in details['skills']]))

    ability_table = Align.center(ability_table, vertical="middle")
    console.print(ability_table)

def display_skills_data(skills_data:dict, console) -> None:
    """
    Create a table based on skills data from the API. Print to terminal. 
    """
    skills_table = Table(title="Information on Skills", row_styles=["dim", ""])
    skills_table.add_column("Ability", style="green")
    skills_table.add_column("Description", style="blue", max_width=100)

    for skill, description in skills_data.items():
        skills_table.add_row(skill.title(), description)

    skills_table = Align.center(skills_table, vertical="middle")
    console.print(skills_table)

def display_class_data(class_data:dict, console) -> None:
    """
    Create a table based on class data from the API. Print to terminal. 
    """
    class_table = Table(title="Information on Classes", row_styles=["dim", ""])
    class_table.add_column("Class", style="bright_red")
    class_table.add_column("Hit Die", style="bright_white")
    class_table.add_column("Proficiencies", style="bright_yellow", max_width=60)
    class_table.add_column("Proficiency Choices", style="bright_green", max_width=60)
    class_table.add_column("Starting Equipment", style="blue", max_width=60)

    for class_value, details in class_data.items():
        class_table.add_row(class_value.title(), str(details['hit_die']),\
                        "\n".join([prof['name'] for prof in details['proficiencies']]),\
                        str(details['proficiency_choices'][0]['desc']),\
                        "\n".join([f"{equipment['quantity']}x {equipment['equipment']['name']}"\
                        for equipment in CLASSES_DATA[class_value]['starting_equipment']])
                        )

    class_table = Align.center(class_table, vertical="middle")
    console.print(class_table)

def display_race_data(race_data:dict, console) -> None:
    """
    Create a table based on class data from the API. Print to terminal. 
    """
    race_table = Table(title="Information on Races", row_styles=["dim", ""])
    race_table.add_column("Race", style="green")
    race_table.add_column("Age Information", style="green4")
    race_table.add_column("Speed", style="spring_green4")
    race_table.add_column("Size", style="turquoise4")
    race_table.add_column("Languages", style="deep_sky_blue3")
    race_table.add_column("Alignment", style="dodger_blue1")
    race_table.add_column("Traits", style="blue")
    race_table.add_column("Ability Bonuses", style="bright_white")

    for race, details in race_data.items():
        race_table.add_row(race.title(),\
                           details['age'],\
                           str(details['speed']),\
                           details['size_description'],\
                           details['language_desc'],\
                           details['alignment'],\
                           "\n".join(([trait['name'] for trait in details['traits']])),
                           "\n".join([f"{ability['ability_score']['name']}: +{ability['bonus']}" 
                            for ability in details['ability_bonuses']])
                           )

    race_table = Align.center(race_table, vertical="middle")
    console.print(race_table)

def display_traits_data(traits_data:dict, console) -> None:
    """
    Create a table based on traits data from the API. Print to terminal. 
    """
    traits_table = Table(title="Information on Traits", row_styles=["dim", ""])
    traits_table.add_column("Trait", style="bright_cyan")
    traits_table.add_column("Description", style="bright_magenta", max_width=100)

    for trait, description in traits_data.items():
        traits_table.add_row(trait.title(), description)

    traits_table = Align.center(traits_table, vertical="middle")
    console.print(traits_table)

def display_alignment_data(alignment_data:dict, console) -> None:
    """
    Create a table based on alignment data from the API. Print to terminal. 
    """
    alignment_table = Table(title="Information on Alignment", row_styles=["dim", ""])
    alignment_table.add_column("Alignment", style="bright_yellow")
    alignment_table.add_column("Abbreviation", style="bright_green")
    alignment_table.add_column("Description", style="bright_red", max_width=40)

    for _, details in alignment_data.items():
        alignment_table.add_row(details['name'], details['abbreviation'], details['desc'])

    alignment_table = Align.center(alignment_table, vertical="middle")
    console.print(alignment_table)

def choose_race(console) -> str:
    """
    Prints a command menu allowing to display race/trait data.
    Returns chosen race(str).
    """
    while True:
        console.print("Your options here:\n\t1: Display Race Information"+\
                      "\n\t2: Display Trait Descriptions\n\t3: Choose your race")
        user_choice = Prompt.ask("What would you like to do?", choices=["1", "2", "3"])
        if user_choice == "1":
            display_race_data(RACES_DATA, console)

        if user_choice == "2":
            display_traits_data(TRAITS_DATA, console)

        if user_choice == "3":
            race_choice = Prompt.ask("Enter your character's race", choices=RACES_DATA.keys())
            return race_choice

def choose_class(console) -> tuple[list[str], str]:
    """
    Prints a command menu allowing to display class/skills data.
    Returns (chosen_proficiencies, class_choice) tuple.
    """
    while True:
        console.print("Your options here:\n\t1: Display Class Information"+\
                      "\n\t2: Display Skills Descriptions\n\t3: Choose your class")
        user_choice = Prompt.ask("What would you like to do?", choices=["1", "2", "3"])
        if user_choice == "1":
            display_class_data(CLASSES_DATA, console)

        if user_choice == "2":
            display_skills_data(SKILLS_DATA, console)

        if user_choice == "3":
            class_choice = Prompt.ask("Enter your character's class", choices=CLASSES_DATA.keys())
            proficiencies_choice = choose_proficiencies(class_choice, console)

            # Add the intrinsic proficiences to the list of chosen proficiencies
            for proficiency in CLASSES_DATA[class_choice]['proficiencies']:
                proficiencies_choice.append(proficiency['name'])
            # Return to the loop with tuple
            return (proficiencies_choice, class_choice)

def choose_proficiencies(class_choice, console) -> list[str]:
    """
    Display available proficiencies and allow user choice.
    Returns chosen_proficiencies(list[str])
    """
    display_skills_data(SKILLS_DATA, console)
    message = "\n"+str(CLASSES_DATA[class_choice]['proficiency_choices'][0]['desc'])
    console.print(message)

    # How many choices are available
    choices = CLASSES_DATA[class_choice]['proficiency_choices'][0]['choose']

    # Available choices kept in a list to be removed once chosen
    # String slicing to remove the "Skill: " at the beginning of the entry
    available_choices = [choice['item']['name'][7:] for choice in \
                         CLASSES_DATA[class_choice]['proficiency_choices'][0]['from']['options']]

    # Initialise empty list to hold result
    proficiency_choices = []
    while choices > 0:
        choice = Prompt.ask("Enter your choice of proficiency", choices=available_choices)
        # Remove chosen proficiency from list of available choices
        available_choices.remove(choice)
        # Append chosen proficiency to result list
        proficiency_choices.append(choice)
        # Reduce choices by one
        choices -= 1

    return proficiency_choices

def create_loop(console, character=None):
    """
    Main creation loop.
    """
    # If character not loaded from file, create a new one
    if not character:
        character = Character()

    character.display_character(console)
    console.print("Welcome to DnD character creator. Above is your character sheet.",
                "\nWe can fill it out in any order, it's really up to you. I will be here to help.",
                "\nYou may choose 'q' to quit or 's' to save. Now, let's start.")

    # To avoid double counting ability bonuses from race assignment keep boolean
    ability_score_chosen = False

    # Allow editing until broken with 'q' or 's'
    while True:
        # User prompted with choices based on IDs in the displayed character sheet
        user_choice = Prompt.ask("\nWhat would you like to fill in? ",
                                 choices=["1", "2", "3", "4", "7", "11", "q", "s"])

        # Name
        if user_choice == "1":
            name = Prompt.ask("Enter your character's name")
            character.name = name
            character.display_character(console)

        # Alignment
        if user_choice == "2":
            display_alignment_data(ALIGNMENT_DATA, console)
            alignment = Prompt.ask("Enter your character's alignment", choices=[alignment['name'] \
                                                        for alignment in ALIGNMENT_DATA.values()])
            character.alignment = alignment
            character.display_character(console)

        # Race
        if user_choice == "3":
            race = choose_race(console)
            character.race = race.title()
            character.speed = str(RACES_DATA[race]['speed'])
            character.languages = [language['name'] for language in RACES_DATA[race]['languages']]
            character.traits = [trait['name'] for trait in RACES_DATA[race]['traits']]
            # Add racial bonus if ability scores already assigned,
            # otherwise this will be done after assigning ability scores
            if ability_score_chosen:
                ability_score.add_racial_bonus(RACES_DATA, race)
                character.ability_scores = ability_score.return_scores_as_dict()
            character.display_character(console)

        # Class
        if user_choice == "4":
            proficiences, character_class = choose_class(console)
            character.character_class = character_class.title()
            character.hit_die = str(CLASSES_DATA[character_class]['hit_die'])
            character.proficiencies = proficiences
            character.equipment = [f"{equipment['quantity']}x {equipment['equipment']['name']}"\
                            for equipment in CLASSES_DATA[character_class]['starting_equipment']]
            character.display_character(console)

        # Ability scores
        if user_choice == "7":
            ability_score = AbilityScoreCalculator()
            console.print("\nCurrently there are two ways to assign ability scores:"+\
            "\n\t1: Standard array (You have [15, 14, 13, 12, 10, 8] to choose from to assign to your scores)"+\
            "\n\t2: Rolled stats (You roll 4d6, discard the lowest roll and assign the sum of the remaining three for each score)")

            option = Prompt.ask("\nHow do you want to assign your ability scores?", choices=["1","2"])
            if option == "1":
                ability_score.standard_array()
            if option == "2":
                ability_score.rolled_choice()

            # If race already assigned, add racial bonus
            if character.race is not None:
                ability_score.add_racial_bonus(RACES_DATA, character.race.lower())

            ability_score_chosen = True

            character.ability_scores = ability_score.return_scores_as_dict()
            character.display_character(console)

        # Backstory
        if user_choice == "11":
            backstory = Prompt.ask("What is your backstory? Go wild")
            character.backstory = backstory
            character.display_character(console)

        # Quit by breaking the loop
        if user_choice == "q":
            console.print("Goodbye!")
            break

        # Save
        if user_choice =="s":
            file_name = Prompt.ask("Please enter your desired file name for this character")
            console.print(f"Your character will be saved in the file {file_name}.json")
            character.save_to_file(file_name)
            break

if __name__ == "__main__":
    # Set up console for printing with rich module
    console = Console()
    # Ask user if they already have a file with a character to load
    has_file = Confirm.ask("Would you like to load an existing file?")

    if not has_file:
        # Trigger the create loop
        create_loop(console)
    else:
        # Ask user for name (if in this directory) or full path of file to load
        file = Prompt.ask("What is the name (or full path) of the file?")
        try:
            character_from_file = Character()
            character_from_file.load_from_file(file)
            # Trigger create loop with loaded character
            create_loop(console, character_from_file)
        except FileNotFoundError as error:
            console.print(f"An error has occurred: {error}")
