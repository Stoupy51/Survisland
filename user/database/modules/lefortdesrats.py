
# Imports
from stewbeet import Item, JsonDict, Mem, Painting, PaintingData


# Main function
def main() -> None:

	# If disabled in config, skip loading this module
	meta: JsonDict = Mem.ctx.meta["survisland"].get("modules", {}).get("lefortdesrats", {})
	if not meta.get("sounds", False):
		Mem.ctx.meta["stewbeet"]["sounds"]["exclude_patterns"].append("lefortdesrats/*")
	if not meta.get("items", False):
		return

	Item(id="signe_cheval", base_item="minecraft:light_blue_dye")
	Item(id="signe_chien", base_item="minecraft:yellow_dye")
	Item(id="signe_cochon", base_item="minecraft:pink_dye")
	Item(id="signe_coq", base_item="minecraft:orange_dye")
	Item(id="signe_dragon", base_item="minecraft:red_dye")
	Item(id="signe_lapin", base_item="minecraft:purple_dye")
	Item(id="signe_mouton", base_item="minecraft:cyan_dye")
	Item(id="signe_rat", base_item="minecraft:gray_dye")
	Item(id="signe_serpent", base_item="minecraft:green_dye")
	Item(id="signe_singe", base_item="minecraft:brown_dye")
	Item(id="signe_taureau", base_item="minecraft:blue_dye")
	Item(id="signe_tigre", base_item="minecraft:white_dye")

	Item(id="lfdr_indice", base_item="minecraft:echo_shard", components={"lore": [{"text":"Made by Timocafe","color":"dark_purple","italic":False}]})
	Item(id="lfdr_royard", base_item="minecraft:heart_of_the_sea", components={"lore": [{"text":"Made by Timocafe","color":"dark_purple","italic":False}]})

	# Add Blockguessr screenshot
	for item in ("lfdr_blockguessr",):
		Painting(id=item, painting_data=PaintingData(
			texture=f"lefortdesrats/{item}",
			author={"text":"Artyu","color":"yellow"},
			width=4,
			height=2
		))

	# Item de carte du fort
	Item(id="lfdr_map", base_item="minecraft:paper")
	for i in range(4):
		Item(id=f"lfdr_floor_{i}", base_item="minecraft:paper")