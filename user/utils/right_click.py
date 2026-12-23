
# Imports
from stewbeet import (
	Advancement,
	Item,
	JsonDict,
	Mem,
	set_json_encoder,
	write_function,
	write_tick_file,
)


# Generates the right click detection system (advancement, switch case, coord stick)
def main() -> None:
	ns: str = Mem.ctx.project_id

	# Right click
	json_content: JsonDict = {"criteria":{"requirement":{"trigger":"minecraft:tick","conditions":{"player":{"type":"minecraft:entity_scores","entity":"this","scores":{f"{ns}.right_click":{"min":1}}}}}},"rewards":{"function":f"{ns}:utils/right_click"}}
	Mem.ctx.data[ns].advancements["right_click"] = set_json_encoder(Advancement(json_content), max_level=-1)
	parchemin = Item.from_id("parchemin")
	deployed_parchemin = Item.from_id("deployed_parchemin")
	cushion = Item.from_id("cushion")
	parchemin_item_model: str = parchemin.components["item_model"]
	deployed_item_model: str = deployed_parchemin.components["item_model"]
	cushion_item_model: str = cushion.components["item_model"]
	write_function(f"{ns}:utils/right_click", f"""
# Advancement revoke
advancement revoke @s only {ns}:right_click

# Switch case
tag @s add {ns}.temp
scoreboard players set #success {ns}.data 0
execute if score #success {ns}.data matches 0 store success score #success {ns}.data if data entity @s SelectedItem.components{{"minecraft:item_model":"{parchemin_item_model}"}} run function {ns}:parchemins/deploy_open
execute if score #success {ns}.data matches 0 store success score #success {ns}.data if data entity @s SelectedItem.components{{"minecraft:item_model":"{deployed_item_model}"}} run function {ns}:parchemins/deploy_close
execute if score #success {ns}.data matches 0 store success score #success {ns}.data if data entity @s SelectedItem.components{{"minecraft:item_model":"{cushion_item_model}"}} run function {ns}:cushion/place
execute if score #success {ns}.data matches 0 store success score #success {ns}.data if data entity @s SelectedItem.components."minecraft:custom_data".{ns}.snuffer positioned ^ ^ ^2 as @p[gamemode=!spectator,tag=!{ns}.temp,distance=..3] at @s run function {ns}:utils/snuffer
execute if score #success {ns}.data matches 0 store success score #success {ns}.data if data entity @s equipment.offhand.components."minecraft:custom_data".{ns}.snuffer positioned ^ ^ ^2 as @p[gamemode=!spectator,tag=!{ns}.temp,distance=..3] at @s run function {ns}:utils/snuffer
execute if score #success {ns}.data matches 0 store success score #success {ns}.data if data entity @s SelectedItem.components."minecraft:custom_data".{ns}.coord_stick run function {ns}:utils/coord_stick
execute if score #success {ns}.data matches 0 store success score #success {ns}.data if items entity @s weapon.mainhand *[custom_data~{{{ns}:{{mirror_freeze:true}}}}] run function {ns}:modes/pr_stoupy/mirror/toggle_freeze
execute if score #success {ns}.data matches 0 store success score #success {ns}.data if data entity @s SelectedItem.components."minecraft:custom_data".{ns}.awards_remote run function {ns}:awards/remote

# Reset score and tag
scoreboard players reset @s {ns}.right_click
tag @s remove {ns}.temp
""")

	# Coord stick
	write_function(f"{ns}:utils/coord_stick", f"""
# Run relative function on the block in front of the player
function #bs.view:at_aimed_block {{run:"function {ns}:utils/relative",with:{{}}}}
""")

	# The swap hands key sends the stick to the off hand: take it back and set a new second position
	stick: str = f"*[custom_data~{{{ns}:{{coord_stick:true}}}}]"
	write_tick_file(f"""
# Coord stick: swap hands key
execute as @a if items entity @s weapon.offhand {stick} unless items entity @s weapon.mainhand {stick} at @s run function {ns}:utils/coord_stick_swap
""")
	write_function(f"{ns}:utils/coord_stick_swap", f"""
# Swap the hands back, an item display holding the other item meanwhile
summon item_display ~ ~ ~ {{Tags:["{ns}.swap"]}}
item replace entity @e[type=item_display,tag={ns}.swap,limit=1] contents from entity @s weapon.mainhand
item replace entity @s weapon.mainhand from entity @s weapon.offhand
item replace entity @s weapon.offhand from entity @e[type=item_display,tag={ns}.swap,limit=1] contents
kill @e[type=item_display,tag={ns}.swap]

function #bs.view:at_aimed_block {{run:"function {ns}:utils/relative_again",with:{{}}}}
""")
	write_function(f"{ns}:utils/relative_again", f"""
# Keep the first position, if there is one
execute if score @s {ns}.relative.x matches -2147483648.. run tag @s add {ns}.relative
function {ns}:utils/relative
""")

