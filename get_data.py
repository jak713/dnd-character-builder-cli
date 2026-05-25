"""
Functions to request and store specific data from the DnD5e API locally.

Julia Kaczmarek 01/04/2026
"""
import json
from pathlib import Path
import requests

data_destination = Path('data')

def request_and_return_data(endpoint):
    """
    Sends GET request to DnD 5e API with endpoint (str).

    Returns the json response.
    """
    url = f"https://www.dnd5eapi.co/api/2014/{endpoint}"
    payload = {}
    headers = {
        'Accept': 'application/json'
    }
    # Set timeout to 20 seconds to prevent program from hanging indefinitely
    response = requests.request("GET", url, headers=headers, data=payload, timeout=20)
    return response.json()

def get_ability_data() -> dict:
    """
    Queries API for ability scores and associated data and saves as json.
    Return dict with the above data.
    """
    data_file_name = "ability_data.json"

    try:
        with open(Path(data_destination, data_file_name), "r", encoding='utf-8') as file:
            ability_score_data = json.load(file)

    except FileNotFoundError:
        # List comprehension to find and store the correct indices for querying the API
        ability_scores = [value['index'] for value in
                        request_and_return_data('ability-scores')['results']]

        # Dictionary comprehension to get ability info
        ability_score_data = {ability: request_and_return_data(f"ability-scores/{ability}") for ability in ability_scores}

        with open(Path(data_destination, data_file_name), "w", encoding='utf-8') as file:
            json.dump(ability_score_data, file, indent=4)
        print(f"Created new file with ability data at {Path(data_destination, data_file_name)}")

    return ability_score_data


def get_skills_descriptions() -> dict:
    """
    Queries API for skills and their descriptions and saves as json.
    Return dict with the above data.
    """
    data_file_name = "skills_data.json"

    try:
        with open(Path(data_destination, data_file_name), "r", encoding='utf-8') as file:
            skills_descriptions = json.load(file)

    except FileNotFoundError:
        skills =  [value['index'] for value in request_and_return_data('skills')['results']]
        skills_descriptions = {skill: \
                            request_and_return_data(f"skills/{skill}")['desc'][0] \
                            for skill in skills}

        with open(Path(data_destination, data_file_name), "w", encoding='utf-8') as file:
            json.dump(skills_descriptions, file, indent=4)
        print(f"Created new file with skills data at {Path(data_destination, data_file_name)}")

    return skills_descriptions


def get_races_data() -> dict:
    """
    Queries API for races, and their associated:
    speed, ability bonuses, alignment, age, size description, languages,
    language description and traits. Saves as json.
    Return dict with the above data.
    """
    data_file_name = "races_data.json"

    try:
        with open(Path(data_destination, data_file_name), "r", encoding='utf-8') as file:
            races_data = json.load(file)

    except FileNotFoundError:
        races = [value['index'] for value in request_and_return_data('races')['results']]
        races_data = {race:request_and_return_data(f"races/{race}") for race in races}
        # races_data = {race: \
        #              {detail:request_and_return_data(f"races/{race}")[detail] \
        #               for detail in ['speed', 'ability_bonuses', \
        #                             'alignment', 'age', \
        #                             'size_description', 'languages', \
        #                             'language_desc', 'traits']} for race in races}

        with open(Path(data_destination, data_file_name), "w", encoding='utf-8') as file:
            json.dump(races_data, file, indent=4)
        print(f"Created new file with races data at {Path(data_destination, data_file_name)}")

    return races_data


def get_classes_data() -> dict:
    """
    Queries API for classes, and their associated:
    hit die, proficiency choices, proficiencies, starting equipment,
    and starting equipment options. Saves as json.
    Return dict with the above data.
    """
    data_file_name = "classes_data.json"

    try:
        with open(Path(data_destination, data_file_name), "r", encoding='utf-8') as file:
            classes_data = json.load(file)

    except FileNotFoundError:
        classes =  [value['index'] for value in request_and_return_data('classes')['results']]
        classes_data = {class_key: request_and_return_data(f"classes/{class_key}") for class_key in classes}
        # classes_data = {class_key: \
        #                 {detail:request_and_return_data(f"classes/{class_key}")[detail] \
        #                  for detail in \
        #                            ['hit_die','proficiency_choices',\
        #                             'proficiencies', 'starting_equipment',\
        #                             'starting_equipment_options', ]} for class_key in classes}

        with open(Path(data_destination, data_file_name), "w", encoding='utf-8') as file:
            json.dump(classes_data, file, indent=4)
        print(f"Created new file with classes data at {Path(data_destination, data_file_name)}")

    return classes_data

def get_traits_data() -> dict:
    """
    Queries API for traits and their descriptions and saves as json.
    Return dict with the above data.
    """
    data_file_name = "traits_data.json"

    try:
        with open(Path(data_destination, data_file_name), "r", encoding='utf-8') as file:
            traits_data = json.load(file)

    except FileNotFoundError:
        traits =  [value['index'] for value in request_and_return_data('traits')['results']]
        traits_data = {k:request_and_return_data(f"traits/{k}")['desc'][0] for k in traits}

        with open(Path(data_destination, data_file_name), "w", encoding='utf-8') as file:
            json.dump(traits_data, file, indent=4)
        print(f"Created new file with traits data at {Path(data_destination, data_file_name)}")

    return traits_data

def get_alignment_data() -> dict:
    """
    Queries API for skills and their associated:
    name, abbreviation and description. Saves as json.
    Return dict with the above data.
    """
    data_file_name = "alignment_data.json"

    try:
        with open(Path(data_destination, data_file_name), "r", encoding='utf-8') as file:
            alignment_data = json.load(file)

    except FileNotFoundError:
        alignments =  [value['index'] for value in request_and_return_data('alignments')['results']]
        alignment_data = {alignment: request_and_return_data(f"alignments/{alignment}") for alignment in alignments}
        # alignment_data = {alignment: \
        #                   {detail:request_and_return_data(f"alignments/{alignment}")[detail] \
        #                    for detail in \
        #                    ['name', 'abbreviation', 'desc']} for alignment in alignments}

        with open(Path(data_destination, data_file_name), "w", encoding='utf-8') as file:
            json.dump(alignment_data, file, indent=4)
        print(f"Created new file with alignmnets data at {Path(data_destination, data_file_name)}")

    return alignment_data

if __name__ == "__main__":
    get_ability_data()
    get_skills_descriptions()
    get_races_data()
    get_classes_data()
    get_traits_data()
    get_alignment_data()