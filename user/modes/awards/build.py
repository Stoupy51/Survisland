""" Builds the panel of the current award (storage temp.award) as display entities, hidden until the animations of anim.py open them.

Positions come from others/awards_command.py, which places every row in blocks from the anchor marker.
Every new entity is tagged new, then build/finish turns it to the anchor's rotation.
"""
# Imports
from dataclasses import dataclass

from stewbeet import Mem, write_function


# Classes
@dataclass(frozen=True)
class RowLayout:
	""" Where a row's label sits against its bar. """
	name: str
	""" The award's layout field in storage: names left of the bars, or longer labels above them. """
	spaces: int
	""" Width of the label's second line in spaces of 8 px, which aligns the first line: 32 at scale 1.5 make 4.8 blocks. """
	bar_length: int
	""" Length of a full bar, in thousandths of a block; the rail behind it runs 0.08 longer. """
	alignment: str
	line_width: int
	translation: str
	scale: str


# Constants
LAYOUTS: list[RowLayout] = [
	RowLayout(name="side", spaces=32, bar_length=5200, alignment="right", line_width=400, translation="-3.2f,-0.364f,0.04f", scale="1.5f"),
	RowLayout(name="above", spaces=72, bar_length=9000, alignment="left", line_width=290, translation="3.9f,0.1f,0.04f", scale="1.25f"),
]
""" Side names end 0.2 before the bar; a sentence above its 9 block bar starts on the bar's start. """


# Functions
def main() -> None:
	generate_header()
	generate_rows()
	generate_mannequins()


def generate_header() -> None:
	ns: str = Mem.ctx.project_id
	t: str = f"{ns}.awards"
	v: str = f"{t}.v"
	award: str = f"storage {ns}:awards temp.award"
	anchor: str = f"@n[type=marker,tag={t}.anchor]"

	write_function(f"{ns}:awards/build/finish", f"""
execute as @e[tag={t}.new] run data modify entity @s Rotation set from entity {anchor} Rotation
tag @e[tag={t}.new] remove {t}.new
""")
	write_function(f"{ns}:awards/build/layout", f"""
# Heights of the header in thousandths of a block above the anchor, from the rows' top the script computed
execute store result score #k {v} run data get {award}.rows
execute store result score #v {v} run data get {award}.top 1000
data modify storage {ns}:awards temp.L set value {{}}
data modify storage {ns}:awards temp.L.title set from {award}.title
data modify storage {ns}:awards temp.L.desc set from {award}.desc
execute store result storage {ns}:awards temp.L.ydesc float 0.001 run scoreboard players add #v {v} 350
execute store result score #d {v} run data get {award}.dlines 250
scoreboard players operation #v {v} += #d {v}
execute store result storage {ns}:awards temp.L.ydiv float 0.001 run scoreboard players add #v {v} 150
execute store result storage {ns}:awards temp.L.ytitle float 0.001 run scoreboard players add #v {v} 130
# The backdrop runs from 0.15 to 0.03 above the title (0.65 tall); its scale counts lines of 0.25 block
scoreboard players add #v {v} 680
execute store result storage {ns}:awards temp.L.bsy int 4 run scoreboard players get #v {v}
execute store result storage {ns}:awards temp.L.ytop float 0.001 run scoreboard players add #v {v} 150
""")
	write_function(f"{ns}:awards/build/header", f"""
# Backdrop, title, gold divider and description, hidden until the title animation opens them
# The backdrop is a space's background: 5 px wide starting 2 px left of the entity, 10 px tall, at 0.025 block per px
execute at {anchor} rotated as {anchor} positioned ^ ^0.15 ^-0.06 run summon text_display ~ ~ ~ {{Tags:["{t}.ui","{t}.new","{t}.backdrop"],text:" ",background:-401600496,transformation:{{translation:[-1.4f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[104f,0f,1f],right_rotation:[0f,0f,0f,1f]}}}}
$scoreboard players set @e[tag={t}.new,tag={t}.backdrop] {t}.sy $(bsy)
$execute at {anchor} rotated as {anchor} positioned ^ ^$(ytitle) ^0.02 run summon text_display ~ ~ ~ {{Tags:["{t}.ui","{t}.new","{t}.title"],text:{{text:"$(title)",color:"#FFD24A",bold:true}},background:0,shadow:1b,line_width:400,transformation:{{translation:[0f,0.12f,0f],left_rotation:[0f,0f,0f,1f],scale:[2.6f,2.6f,2.6f],right_rotation:[0f,0f,0f,1f]}},text_opacity:4b}}
$execute at {anchor} rotated as {anchor} positioned ^ ^$(ydiv) ^0.01 run summon block_display ~ ~ ~ {{Tags:["{t}.ui","{t}.new","{t}.divider"],block_state:{{Name:"yellow_concrete"}},brightness:{{sky:15,block:15}},transformation:{{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[0f,0.03f,0.01f],right_rotation:[0f,0f,0f,1f]}}}}
$execute at {anchor} rotated as {anchor} positioned ^ ^$(ydesc) ^0.02 run summon text_display ~ ~ ~ {{Tags:["{t}.ui","{t}.new","{t}.desc"],text:{{text:"$(desc)",color:"#C9CDD6"}},background:0,shadow:1b,line_width:360,transformation:{{translation:[0f,-0.08f,0f],left_rotation:[0f,0f,0f,1f],scale:[1f,1f,1f],right_rotation:[0f,0f,0f,1f]}},text_opacity:4b}}
execute at {anchor} rotated as {anchor} positioned ^ ^0.15 ^-0.04 run summon block_display ~ ~ ~ {{Tags:["{t}.ui","{t}.new","{t}.frame"],block_state:{{Name:"yellow_concrete"}},brightness:{{sky:15,block:15}},transformation:{{translation:[-0.1f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[0f,0.025f,0.01f],right_rotation:[0f,0f,0f,1f]}}}}
$execute at {anchor} rotated as {anchor} positioned ^ ^$(ytop) ^-0.04 run summon block_display ~ ~ ~ {{Tags:["{t}.ui","{t}.new","{t}.frame"],block_state:{{Name:"yellow_concrete"}},brightness:{{sky:15,block:15}},transformation:{{translation:[-0.1f,-0.025f,0f],left_rotation:[0f,0f,0f,1f],scale:[0f,0.025f,0.01f],right_rotation:[0f,0f,0f,1f]}}}}
function {ns}:awards/build/finish
""")


def generate_rows() -> None:
	ns: str = Mem.ctx.project_id
	t: str = f"{ns}.awards"
	v: str = f"{t}.v"
	temp: str = f"storage {ns}:awards temp"
	anchor: str = f"@n[type=marker,tag={t}.anchor]"

	write_function(f"{ns}:awards/build/rows", f"""
execute if score #r {v} >= #k {v} run return 0
execute store result {temp}.at.r int 1 run scoreboard players get #r {v}
function {ns}:awards/build/row with {temp}.at
scoreboard players add #r {v} 1
function {ns}:awards/build/rows
""")
	write_function(f"{ns}:awards/build/row", f"""
# Row $(r) of the award, its bar's bottom left corner at (x, y) from the anchor as the script placed it
$data modify {temp}.R set from {temp}.award.rows[$(r)]
$data modify {temp}.R.r set value $(r)
$data modify {temp}.R.color set from {temp}.colors[$(r)]
data modify {temp}.R.x set from {temp}.award.x
data modify {temp}.R.text set value [""]
data modify {temp}.heads set value []
data modify {temp}.heads set from {temp}.R.mcs
function {ns}:awards/build/heads
execute if data {temp}.award{{layout:"above"}} run function {ns}:awards/build/row_above with {temp}.R
execute unless data {temp}.award{{layout:"above"}} run function {ns}:awards/build/row_side with {temp}.R
execute store result score @e[tag={t}.new] {t}.row run data get {temp}.R.r
execute store result score @e[tag={t}.new] {t}.pct run data get {temp}.R.pct
execute if data {temp}.R{{win:1b}} run tag @e[tag={t}.new] add {t}.win
function {ns}:awards/build/finish
""")
	write_function(f"{ns}:awards/build/heads", f"""
# Prepends one skin head per player of the row to its label
execute unless data {temp}.heads[0] run return 0
data modify {temp}.h.mc set from {temp}.heads[0]
function {ns}:awards/build/head with {temp}.h
data remove {temp}.heads[0]
function {ns}:awards/build/heads
""")
	write_function(f"{ns}:awards/build/head", f"""
$data modify {temp}.R.text append value {{object:"player",player:{{name:"$(mc)"}}}}
data modify {temp}.R.text append value " "
""")

	for layout in LAYOUTS:
		spaces: str = " " * layout.spaces
		rail_length: int = layout.bar_length + 80
		write_function(f"{ns}:awards/build/row_{layout.name}", f"""
$data modify {temp}.R.text append value {{text:"$(name)",color:"white"}}
data modify {temp}.R.text append value "\\n"
data modify {temp}.R.text append value "{spaces}"
$execute at {anchor} rotated as {anchor} positioned ^$(x) ^$(y) ^ run summon block_display ~ ~ ~ {{Tags:["{t}.ui","{t}.new","{t}.unfold","{t}.rail"],block_state:{{Name:"gray_concrete"}},brightness:{{sky:9,block:9}},transformation:{{translation:[-0.04f,-0.03f,-0.03f],left_rotation:[0f,0f,0f,1f],scale:[0f,0.42f,0.02f],right_rotation:[0f,0f,0f,1f]}}}}
$execute at {anchor} rotated as {anchor} positioned ^$(x) ^$(y) ^ run summon block_display ~ ~ ~ {{Tags:["{t}.ui","{t}.new","{t}.bar"],block_state:{{Name:"$(color)"}},brightness:{{sky:15,block:15}},transformation:{{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[0f,0.36f,0.03f],right_rotation:[0f,0f,0f,1f]}}}}
$execute at {anchor} rotated as {anchor} positioned ^$(x) ^$(y) ^ run summon text_display ~ ~ ~ {{Tags:["{t}.ui","{t}.new","{t}.unfold","{t}.name"],alignment:"{layout.alignment}",background:0,shadow:1b,line_width:{layout.line_width},text:"",transformation:{{translation:[{layout.translation}],left_rotation:[0f,0f,0f,1f],scale:[{layout.scale},{layout.scale},{layout.scale}],right_rotation:[0f,0f,0f,1f]}},text_opacity:4b}}
$execute at {anchor} rotated as {anchor} positioned ^$(x) ^$(y) ^ run summon text_display ~ ~ ~ {{Tags:["{t}.ui","{t}.new","{t}.pct"],alignment:"left",background:0,shadow:1b,text:["",{{text:"0 %",bold:true}},"\\n","          "],transformation:{{translation:[0.93f,-0.364f,0.04f],left_rotation:[0f,0f,0f,1f],scale:[1.5f,1.5f,1.5f],right_rotation:[0f,0f,0f,1f]}},text_opacity:4b}}
data modify entity @n[tag={t}.new,tag={t}.name] text set from {temp}.R.text
scoreboard players set @e[tag={t}.new,tag={t}.rail] {t}.sy {rail_length}
scoreboard players set @e[tag={t}.new,tag={t}.pct] {t}.ofs 930
execute store result score @e[tag={t}.new,tag=!{t}.rail,tag=!{t}.name] {t}.wmax run data get {temp}.R.share {layout.bar_length}
""")


def generate_mannequins() -> None:
	ns: str = Mem.ctx.project_id
	t: str = f"{ns}.awards"
	v: str = f"{t}.v"
	temp: str = f"storage {ns}:awards temp"
	podium: str = f"@n[type=marker,tag={t}.podium]"
	new: str = f"@e[tag={t}.newm]"

	write_function(f"{ns}:awards/build/mannequins", f"""
# One mannequin per player of the first winning row, 1.1 block apart and centered on the podium
execute store result {temp}.at.r int 1 run scoreboard players get @n[tag={t}.name,tag={t}.win] {t}.row
function {ns}:awards/build/mannequins_of with {temp}.at
""")
	write_function(f"{ns}:awards/build/mannequins_of", f"""
data modify {temp}.heads set value []
$data modify {temp}.heads set from {temp}.award.rows[$(r)].mcs
execute store result score #n {v} run data get {temp}.heads
scoreboard players operation #u {v} = #n {v}
scoreboard players remove #u {v} 1
scoreboard players operation #u {v} *= #-550 {v}
function {ns}:awards/build/mannequin_loop
""")
	write_function(f"{ns}:awards/build/mannequin_loop", f"""
execute unless data {temp}.heads[0] run return 0
data modify {temp}.h.mc set from {temp}.heads[0]
execute store result {temp}.h.u float 0.001 run scoreboard players get #u {v}
function {ns}:awards/build/mannequin with {temp}.h
data remove {temp}.heads[0]
scoreboard players add #u {v} 1100
function {ns}:awards/build/mannequin_loop
""")
	write_function(f"{ns}:awards/build/mannequin", f"""
$execute at {podium} rotated as {podium} positioned ^$(u) ^ ^ run summon mannequin ~ ~ ~ {{Tags:["{t}.ui","{t}.mannequin","{t}.newm"],profile:{{name:"$(mc)"}},hide_description:1b,immovable:1b,Invulnerable:1b,NoGravity:1b,attributes:[{{id:"minecraft:scale",base:0.0625d}}]}}
execute as {new} run data modify entity @s Rotation set from entity {podium} Rotation
execute at {new} run particle minecraft:poof ~ ~0.8 ~ 0.3 0.5 0.3 0.03 35 force
execute at {new} run particle minecraft:totem_of_undying ~ ~1 ~ 0.2 0.4 0.2 0.45 45 force
execute at {new} run particle minecraft:dust{{color:[1.0,0.82,0.29],scale:1.4}} ~ ~1 ~ 0.4 0.8 0.4 0 40 force
tag {new} remove {t}.newm
""")

