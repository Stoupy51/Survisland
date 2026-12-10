""" Dropping the remote gives it back and opens a dialog with one button per award, three columns wide, whose tooltip shows the award.

A button runs a trigger, which needs no permission: a dialog button running /function would first ask for confirmation.
"""
# Imports
from stewbeet import (
	Advancement,
	JsonDict,
	Mem,
	set_json_encoder,
	write_function,
	write_load_file,
)


# Functions
def main() -> None:
	ns: str = Mem.ctx.project_id
	t: str = f"{ns}.awards"
	v: str = f"{t}.v"
	temp: str = f"storage {ns}:awards temp"
	remote: str = f"*[custom_data~{{{ns}:{{awards_remote:true}}}}]"

	write_load_file(f"""
# Awards remote: dropping it opens the menu, whose buttons set the trigger to the award's index + 1
scoreboard objectives add {t}.drop minecraft.dropped:minecraft.warped_fungus_on_a_stick
scoreboard objectives add {t}.goto trigger
""")
	for name, objective in (("dropped", f"{t}.drop"), ("goto", f"{t}.goto")):
		advancement: JsonDict = {"criteria": {"requirement": {"trigger": "minecraft:tick", "conditions": {"player": [
			{"condition": "minecraft:entity_scores", "entity": "this", "scores": {objective: {"min": 1}}},
		]}}}, "rewards": {"function": f"{ns}:awards/menu/{name}"}}
		Mem.ctx.data[ns].advancements[f"awards_{name}"] = set_json_encoder(Advancement(advancement), max_level=-1)

	write_function(f"{ns}:awards/menu/dropped", f"""
advancement revoke @s only {ns}:awards_dropped
scoreboard players reset @s {t}.drop
execute as @e[type=item,distance=..4] if items entity @s contents {remote} run tag @s add {t}.dropped
execute unless entity @n[type=item,tag={t}.dropped] run return fail
# Back in the hand it left, or picked up again at once when it was thrown from the inventory
execute unless items entity @s weapon.mainhand * run item replace entity @s weapon.mainhand from entity @n[type=item,tag={t}.dropped] contents
execute if items entity @s weapon.mainhand {remote} run kill @e[type=item,tag={t}.dropped]
execute as @e[type=item,tag={t}.dropped] run data merge entity @s {{PickupDelay:0s,Tags:[]}}
tp @e[type=item,tag={t}.dropped] @s
function {ns}:awards/menu/open
""")
	write_function(f"{ns}:awards/menu/open", f"""
execute unless data storage {ns}:awards data.awards[0] run return run tellraw @s {{text:"Aucun award chargé : lance d'abord la commande du script.",color:"red"}}
function {ns}:awards/setup
data modify {temp}.menu set value []
data modify {temp}.left set from storage {ns}:awards data.awards
scoreboard players set #i {v} 0
function {ns}:awards/menu/entries
scoreboard players enable @s {t}.goto
function {ns}:awards/menu/show with {temp}
""")
	write_function(f"{ns}:awards/menu/entries", f"""
execute unless data {temp}.left[0] run return 0
execute store result {temp}.at.i int 1 run scoreboard players add #i {v} 1
function {ns}:awards/menu/entry with {temp}.at
data modify {temp}.menu[-1].label.text set from {temp}.left[0].title
data modify {temp}.menu[-1].tooltip[1].text set from {temp}.left[0].desc
data modify {temp}.rows set from {temp}.left[0].rows
function {ns}:awards/menu/nominees
data remove {temp}.left[0]
function {ns}:awards/menu/entries
""")
	write_function(f"{ns}:awards/menu/entry", f"""
# Buttons of 130 px rather than the default 150 keep the three columns on screen in a small window
$data modify {temp}.menu append value {{width:130,label:{{text:""}},tooltip:["",{{text:"",color:"gray"}},{{text:"\\n\\nNominés :",color:"gold"}}],action:{{type:"run_command",command:"trigger {t}.goto set $(i)"}}}}
""")
	write_function(f"{ns}:awards/menu/nominees", f"""
execute unless data {temp}.rows[0] run return 0
data modify {temp}.menu[-1].tooltip append value "\\n- "
data modify {temp}.menu[-1].tooltip append from {temp}.rows[0].name
data remove {temp}.rows[0]
function {ns}:awards/menu/nominees
""")
	write_function(f"{ns}:awards/menu/show", """
$dialog show @s {type:"minecraft:multi_action",title:{text:"Awards",color:"gold",bold:true},columns:3,exit_action:{label:"Fermer"},actions:$(menu)}
""")
	write_function(f"{ns}:awards/menu/goto", f"""
advancement revoke @s only {ns}:awards_goto
execute store result {temp}.goto.i int 1 run scoreboard players remove @s {t}.goto 1
scoreboard players reset @s {t}.goto
# Only a host carrying a remote drives the panel, whoever set the score
execute unless items entity @s container.* {remote} unless items entity @s weapon.offhand {remote} run return fail
function {ns}:awards/show with {temp}.goto
""")

