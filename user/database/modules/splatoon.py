
# Imports
import stouputils as stp
from stewbeet import Item, JsonDict, Mem

# Constants
WEAPONS: tuple[str, ...] = ("splatoon_gun", "splatoon_roller", "splatoon_splatterscope")
""" Their ink tank is gray in the atlas and carries a tintindex, so that it takes the color of the dye. """


# Main function
def main() -> None:
	ns: str = Mem.ctx.project_id

	# If disabled in config, skip loading this module
	meta: JsonDict = Mem.ctx.meta["survisland"].get("modules", {}).get("splatoon", {})
	if not meta.get("items", False):
		return

	for weapon in WEAPONS:
		model: JsonDict = stp.json_load(f"{Mem.ctx.directory}/assets/models/splatoon/{weapon}.json")
		for k in model["textures"]:
			model["textures"][k] = f"{ns}:item/splatoon_atlas"
		Item(id=weapon, base_item="minecraft:warped_fungus_on_a_stick", manual_category="misc", override_model=model)

