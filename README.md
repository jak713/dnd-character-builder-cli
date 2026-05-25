# D\&D Character Builder CLI

This project uses the [D\&D 5e SRD API](https://5e-bits.github.io/docs/). This is a database of information on various aspects of the Dungeons and Dragons table-top RPG. The API is queried in [get_data.py](get_data.py) and the relevant data ([see the checklist at the bottom of this file for examples of relevant data](#character-creator-checklist)) is saved to individual files in the [data directory](/Assignment2/data/). 

This project also uses the Python library [Rich](https://rich.readthedocs.io/en/stable/introduction.html) for displaying content in the terminal.

## Setup
1. Clone the repository: `git clone <this-repo>`
2. Navigate to the directory: `cd dnd-character-builder-cli`
5. Create a virtual environment: `python3 -m venv .venv`
6. Activate the environment: `source .venv/bin/activate`
7. Install requirements with pip: `pip install -r requirements.txt`

## Running
To run: `python3 create.py`

## Example
Below is an example of loading in a previously-made character sheet and filling in the ability scores via random roll.
![example_gif](assignment2.gif)

### Character Creator Checklist

<details>
<summary>Character Creator Checklist (Features):</summary>

- [x] Name
- [x] Alignment
- [x] Race
- [x] Class
- [x] Display Information on Classes/Skills/Races/Traits/Alignments
- [x] Backstory
- [x] Ability Scores:
  - [x] Standard Array
  - [x] Rolled (random dice)
- [x] Save character to a file 
- [x] Load character from a file
</details>

<details>
<summary>TODO</summary>

This is not required for basic functionality but would make it more complex and accurate to the game:
- [ ] Language options for race choice of human/half-elf
- [ ] Point buy ability score (all start at 8, 27 to distribute, 15 max per stat)
- [ ] Starting equipment choice when choosing class
- [ ] Add proficiencies from traits
- [ ] Store character sheets in a hidden folder and load them up if requested, rather than inputting a whole path/filename
- [ ] Implement tests

</details>
