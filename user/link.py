
# Imports
from beet import EntityTypeTag
from stewbeet import Context, official_lib_used, set_json_encoder
from stewbeet.dependencies import OFFICIAL_LIBS

from user.database.idols import generate_pendent_system
from user.modes.all_together import main as generate_all_together
from user.modes.awards import main as generate_awards
from user.modes.pr_stoupy import main as generate_pr_stoupy
from user.utils.cushion_placement import main as generate_cushion_placement
from user.utils.dyeable_items import main as generate_dyeable_items
from user.utils.font import main as generate_screamer
from user.utils.item_modifiers import main as generate_books_modifiers
from user.utils.parchemins import main as generate_parchemins
from user.utils.player_head import main as generate_player_head
from user.utils.pop_ups import main as generate_pop_ups
from user.utils.right_click import main as generate_right_click
from user.utils.scheduled_functions import main as generate_scheduled_functions
from user.utils.url import main as generate_url


# Main function is run just before making finalyzing the build process (zip, headers, lang, ...)
def beet_default(ctx: Context) -> None:
	generate_scheduled_functions()
	generate_right_click()
	generate_dyeable_items()
	generate_cushion_placement()
	generate_parchemins()
	generate_pendent_system()
	generate_url()
	generate_books_modifiers()
	generate_pop_ups()
	generate_screamer()
	generate_player_head()
	generate_all_together()
	generate_pr_stoupy()
	generate_awards()

	# Force enable a all modules from Bookshelf (https://docs.mcbookshelf.dev/en/latest/modules/dump.html)
	for module in OFFICIAL_LIBS:
		if module.startswith(("bs.", "smithed.")) or module in ("cinemalya",):
			official_lib_used(module)

	# Delete quick actions (manual)
	if ctx.data["minecraft"].dialogs_tags.get("quick_actions"):
		del ctx.data["minecraft"].dialogs_tags["quick_actions"]

	# Pigs (shopping kart), chickens and striders keep their rider under water
	ctx.data["minecraft"].entity_type_tags["dismounts_underwater"] = set_json_encoder(EntityTypeTag({"replace": True, "values": [
		"camel", "donkey", "happy_ghast", "horse", "llama", "mule", "ravager", "spider", "trader_llama", "zombie_horse",
	]}))

	# Prevent some crafts, along with the advancement that unlocks them: a reference to a missing recipe stops the server
	ctx.data.mcmeta.data["filter"] = {
		"block": [
			{"namespace": "minecraft","path": "recipe/composter"},
			{"namespace": "minecraft","path": "advancement/recipes/decorations/composter"},
		]
	}

	# 3D renders
	from stewbeet.core.utils.fonts.item_images import generate_all_iso_renders  # pyright: ignore[reportMissingTypeStubs]
	iso_renders_cache: str = f"{ctx.directory}/iso_renders"
	generate_all_iso_renders(ignore_vanilla=True, ignore_painting=True)

	# all_items.png showcase grid
	from PIL import Image
	from stewbeet.plugins.ingame_manual.paths import template_path  # pyright: ignore[reportMissingTypeStubs]
	from stewbeet.plugins.ingame_manual.showcase import generate_showcase_images  # pyright: ignore[reportMissingTypeStubs]
	simple_case: Image.Image = Image.open(template_path("simple_case_no_border.png"))
	generate_showcase_images(2, {}, simple_case, iso_renders_cache)

