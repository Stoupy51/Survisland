
# Imports
from stewbeet import Item

# Constants
DISPLAYS: tuple[str, ...] = (
	"thirdperson_righthand", "thirdperson_lefthand", "firstperson_righthand", "firstperson_lefthand",
	"ground", "gui", "head", "fixed", "on_shelf",
)

def main() -> None:

	Item(id="icon")
	Item(id="laser_gun", components={"max_stack_size": 64})

	Item(
		id="coord_stick",
		base_item="minecraft:warped_fungus_on_a_stick",
		components={
			"item_model": "minecraft:stick",
			"enchantment_glint_override": True,
		}
	)

	Item(
		id="awards_remote",
		base_item="minecraft:warped_fungus_on_a_stick",
		manual_category="misc",
		components={
			"item_name": {"text": "Télécommande des awards", "color": "gold"},
			"lore": [
				{"text": "Clic droit : étape suivante", "color": "gray", "italic": False},
				{"text": "Accroupi + clic droit : étape précédente", "color": "gray", "italic": False},
				{"text": "Jeter : choisir un award", "color": "gray", "italic": False},
				{"text": "Tous les hosts pilotent le même panneau", "color": "dark_gray", "italic": False},
			],
			"use_cooldown": {"seconds": 0.5},
		}
	)

	Item(id="temp_item", components={"item_model": "minecraft:air"})
	Item(id="black_letter", base_item="minecraft:written_book")

	Item(id="monocoin", manual_category="misc")
	Item(id="piece_sos", manual_category="misc", components={"item_name": {"text":"Pièce SOS","color":"light_purple","italic":False}})
	Item(id="jester_token", manual_category="misc")
	Item(id="grimoire", manual_category="misc")
	Item(id="corne_de_brume", manual_category="misc",components={"lore": [{"text":"Made by Fhara","color":"gold","italic":False}],"item_name": {"text":"Corne de Brume","color":"gold","italic":False}})

	# For Village Schtroumpf
	Item(id="str_preuve", manual_category="misc")
	Item(id="str_voir", manual_category="misc")
	Item(id="str_vous", manual_category="misc")

	# For Tous en Somme
	Item(id="carte_moins", manual_category="misc")
	Item(id="carte_plus", manual_category="misc")
	Item(id="carte_fois", manual_category="misc")

	# Cards 0 to 8
	for i in range(9):
		Item(
			id=f"card_{i}",
			manual_category="misc",
			components={"lore": [{"text":"Made by Canfav","color":"gold","italic":False}]}
		)

	Item(id="gland", manual_category="misc")
	Item(id="water_gun", manual_category="misc")
	Item(id="pass_du_bureau_de_giovanni", manual_category="misc")
	Item(id="filet_a_papillons", manual_category="misc")

