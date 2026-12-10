""" Cérémonie des awards : un panneau dans le monde montre chaque award, ses nominés puis son gagnant, une étape par clic de télécommande.

Le mode d'emploi pour les hosts est dans others/awards.md, et others/awards_command.py remplit la storage survisland:awards data.awards
à partir des réponses du formulaire.

# Les étapes
#step dit où en est l'award courant (#award, son index) : 1 titre, 2 nominés, 3 révélation, 4 la carte "Fin" après le dernier award.
#anim vaut le numéro de l'animation en cours, 0 quand elle est finie : next et prev ne font rien tant qu'elle tourne.

# Dans le code
build.py construit le panneau en entités d'affichage cachées, anim.py les anime image par image avec les effets de fx/.
"""
# Imports
from stewbeet import Mem, write_function

from . import anim, build, menu

# Constants
BAR_COLORS: list[str] = ["light_blue_concrete", "lime_concrete", "orange_concrete", "magenta_concrete", "cyan_concrete", "pink_concrete", "purple_concrete", "red_concrete", "blue_concrete", "green_concrete"]
""" Bar block of each row, by row index. """
OBJECTIVES: list[str] = ["v", "row", "pct", "sy", "wmax", "ofs"]
""" Suffixes of the scoreboards, v holding the ceremony's state on fake players and the others per entity values. """
CONSTANTS: list[int] = [4, -4, -550, 1000]
""" Numbers the functions multiply or divide by, each kept on the fake player #<number>. """
EASE: list[int] = [0, 97, 187, 271, 349, 421, 488, 549, 606, 657, 704, 746, 784, 818, 848, 875, 898, 919, 936, 951, 963, 973, 981, 987, 992, 995, 998, 999, 1000, 1000, 1000]
""" Ease-out curve of the reveal in thousandths, one value per growth frame. """
END_CARD: str = '{title:"Fin",desc:"",dlines:3,top:3.34f}'
""" The award shown past the last one, as tall as an award with a three line description. """


# Functions
def main() -> None:
	generate_setup()
	generate_steps()
	generate_places()
	build.main()
	anim.main()
	menu.main()


def generate_setup() -> None:
	ns: str = Mem.ctx.project_id
	t: str = f"{ns}.awards"
	v: str = f"{t}.v"
	objectives: str = "\n".join(f"scoreboard objectives add {t}.{name} dummy" for name in OBJECTIVES)
	constants: str = "\n".join(f"scoreboard players set #{n} {v} {n}" for n in CONSTANTS)
	colors: str = ",".join(f'"{color}"' for color in BAR_COLORS)
	ease: str = ",".join(str(value) for value in EASE)

	write_function(f"{ns}:awards/setup", f"""
# Objectives, constants, bar colors, the ease-out curve of the reveal, and the team that outlines the winners' mannequins in gold
{objectives}
team add {t}.gold
team modify {t}.gold color gold
{constants}
data modify storage {ns}:awards temp.colors set value [{colors}]
data modify storage {ns}:awards ease set value [{ease}]
execute unless score #award {v} matches 0.. run scoreboard players set #award {v} 0
""")
	write_function(f"{ns}:awards/clear", f"""
kill @e[tag={t}.ui]
scoreboard players set #close {v} 0
scoreboard players set #anim {v} 0
scoreboard players set #step {v} 0
""")


def generate_steps() -> None:
	ns: str = Mem.ctx.project_id
	t: str = f"{ns}.awards"
	v: str = f"{t}.v"

	write_function(f"{ns}:awards/remote", f"""
# Right click with the remote: next step, or back one while sneaking; every remote drives the same panel
execute if predicate {{condition:"minecraft:entity_properties",entity:"this",predicate:{{flags:{{is_sneaking:true}}}}}} run return run function {ns}:awards/prev
function {ns}:awards/next
""")
	write_function(f"{ns}:awards/next", f"""
# The host's single button: title, then nominees, then the reveal, then the next award
execute if score #anim {v} matches 1.. run return fail
execute if score #step {v} matches 4 run return run function {ns}:awards/step/close
execute unless score #step {v} matches 1.. run return run function {ns}:awards/show_current
execute if score #step {v} matches 1 run return run function {ns}:awards/step/nominees
execute if score #step {v} matches 2 run return run function {ns}:awards/step/reveal
function {ns}:awards/step/outro
""")
	write_function(f"{ns}:awards/prev", f"""
# Back one step on the same title card: the nominees leave, or the reveal goes back to the nominees animated again;
# a title goes back to the previous award, shown revealed at once
execute if score #anim {v} matches 1.. run return fail
execute if score #step {v} matches 2 run function {ns}:awards/back/rows
execute if score #step {v} matches 2 run return run scoreboard players set #step {v} 1
execute if score #step {v} matches 3 run function {ns}:awards/back/rows
execute if score #step {v} matches 3 run return run function {ns}:awards/step/nominees
execute if score #award {v} matches ..0 run return fail
scoreboard players remove #award {v} 1
function {ns}:awards/show_current
function {ns}:awards/anim/skip
function {ns}:awards/step/nominees
function {ns}:awards/anim/skip
function {ns}:awards/step/reveal
function {ns}:awards/anim/skip
""")
	write_function(f"{ns}:awards/show", f"""
# Starts the award of index $(i) on its title card: function {ns}:awards/show {{i:0}}
# Past the last award, the card says "Fin" and stays: step 4 is the end, which next leaves alone and prev leaves for the last award
function {ns}:awards/setup
function {ns}:awards/clear
execute unless entity @n[type=marker,tag={t}.anchor] run return run tellraw @a {{text:"Place d'abord le panneau : /function {ns}:awards/place/panel",color:"red"}}
$scoreboard players set #award {v} $(i)
data modify storage {ns}:awards temp.award set value {END_CARD}
$data modify storage {ns}:awards temp.award set from storage {ns}:awards data.awards[$(i)]
function {ns}:awards/build/layout
function {ns}:awards/build/header with storage {ns}:awards temp.L
scoreboard players set #step {v} 1
$execute unless data storage {ns}:awards data.awards[$(i)] run scoreboard players set #step {v} 4
scoreboard players set #anim {v} 1
function {ns}:awards/anim/start
""")
	write_function(f"{ns}:awards/show_current", f"""
execute store result storage {ns}:awards temp.at.i int 1 run scoreboard players get #award {v}
function {ns}:awards/show with storage {ns}:awards temp.at
""")
	write_function(f"{ns}:awards/step/nominees", f"""
scoreboard players set #r {v} 0
function {ns}:awards/build/rows
scoreboard players set #step {v} 2
scoreboard players set #anim {v} 2
function {ns}:awards/anim/start
""")
	write_function(f"{ns}:awards/step/reveal", f"""
scoreboard players set #step {v} 3
scoreboard players set #anim {v} 3
function {ns}:awards/anim/start
""")
	write_function(f"{ns}:awards/step/close", f"""
# The end card folds away on the second click, so one stray click never empties the panel
execute if score #close {v} matches 0 run title @s actionbar {{text:"Clic droit encore une fois pour fermer le panneau",color:"gold"}}
execute if score #close {v} matches 0 run return run scoreboard players set #close {v} 1
function {ns}:awards/step/outro
""")
	write_function(f"{ns}:awards/step/outro", f"""
scoreboard players set #anim {v} 4
function {ns}:awards/anim/start
""")
	write_function(f"{ns}:awards/back/rows", f"""
# Removes the nominees, their bars and the mannequins, and keeps the title card
kill @e[tag={t}.ui,tag=!{t}.backdrop,tag=!{t}.title,tag=!{t}.desc,tag=!{t}.divider,tag=!{t}.frame]
""")


def generate_places() -> None:
	ns: str = Mem.ctx.project_id
	t: str = f"{ns}.awards"

	write_function(f"{ns}:awards/place/panel", f"""
# Run where the bottom middle of the panel goes, looking at the audience: the panel faces where you look
function {ns}:awards/setup
kill @e[type=marker,tag={t}.anchor]
summon marker ~ ~ ~ {{Tags:["{t}.anchor"]}}
data modify entity @n[type=marker,tag={t}.anchor] Rotation set from entity @s Rotation
data modify entity @n[type=marker,tag={t}.anchor] Rotation[1] set value 0f
tellraw @s {{text:"Panneau des awards placé ici, face à la direction de ton regard.",color:"green"}}
""")
	write_function(f"{ns}:awards/place/podium", f"""
# Run where the winner's mannequin stands, looking where it must look
kill @e[type=marker,tag={t}.podium]
summon marker ~ ~ ~ {{Tags:["{t}.podium"]}}
data modify entity @n[type=marker,tag={t}.podium] Rotation set from entity @s Rotation
data modify entity @n[type=marker,tag={t}.podium] Rotation[1] set value 0f
tellraw @s {{text:"Podium du gagnant placé ici.",color:"green"}}
""")

