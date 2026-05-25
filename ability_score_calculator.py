"""
This file contains the AbilityScoreCalculator class, 
which is used to hold and manipulate ability scores.
Julia Kaczmarek 04/04/2026
"""
import random
from rich.prompt import Prompt

class AbilityScoreCalculator:
    """
    Class to hold and update ability score.
    """
    def __init__(self):
        self.str = 0
        self.dex = 0
        self.con = 0
        self.int = 0
        self.wis = 0
        self.cha = 0


    def standard_array(self):
        """Uses predefined array of 6 scores to assign."""
        available_scores = ["15","14","13","12","10","8"]
        available_abilities = ["str", "dex", "con", "int", "wis", "cha"]
        while len(available_scores) > 0:
            ability_choice = Prompt.ask("Which ability do you want to assign a score to?",
                                        choices=available_abilities)
            # Remove chosen ability from list
            available_abilities.remove(ability_choice)

            score_choice = Prompt.ask("Enter desired score", choices=available_scores)
            # Remove chosen score from list
            available_scores.remove(score_choice)

            # Get current score if race bonuses already added
            current = getattr(self, ability_choice)
            setattr(self, ability_choice, int(score_choice)+current)


    def rolled_choice(self):
        """
        Rolls 4*d6, drops the lowest result
        and sum remaining 3 for each ability score.
        """
        available_abilities = ["str", "dex", "con", "int", "wis", "cha"]
        for ability in available_abilities:
            Prompt.ask("\nPress enter to roll")
            print("Rolling 4d6...") # An inbuilt function here (print)
            # Initialise empty list for each 4d6 roll
            rolls = []
            for _ in range(4):
                # Populate rolls list with four random number between 1 and 6
                rolls.append(random.randint(1,6))

            print(f"You have rolled: {", ".join(str(roll) for roll in rolls)}")

            # Sorting to find the lowest roll
            rolls.sort() # An inbuilt function here (sort)
            print(f"{rolls[0]} is the lowest, so we shall discount it.")

            score = sum(rolls[1:]) # An inbuilt function here (sum)
            print(f"Assigning {score} to {ability}")

            # Get current score if race bonuses already added
            current = getattr(self, ability)
            setattr(self, ability, score+current)


    def add_racial_bonus(self, race_data, race) -> None:
        """
        Find ability bonus from races_data based on race key. 
        Add points to class attributes.
        """
        # Get an iterable dict of {ability-index:bonus} for the chosen race
        ability_bonus = {ability['ability_score']['index']:ability['bonus']\
                         for ability in race_data[race]['ability_bonuses']}
        # Iterate over the ability bonus dict to add the bonus
        for ability, bonus in ability_bonus.items():
            # Get current score if ability scores already calculated
            current = getattr(self, ability)
            setattr(self, ability, current+bonus)


    def return_scores_as_dict(self) -> dict:
        """Returns a dictionary of the attributes with proper names as keys."""
        return {"Strength": self.str,
                "Dexterity": self.dex,
                "Constitution": self.con,
                "Intelligence": self.int,
                "Wisdom": self.wis,
                "Charisma": self.cha}
