""" The ceremony's animations: a frame loop at 20 a second plays the timeline of the running step, built from the effects of fx/.

Every timeline counts frames in #t from 1 and ends by setting #anim to 0, which stops the loop and lets the remote click again.
"""
# Imports
from stewbeet import Mem, write_function


# Functions
def main() -> None:
	generate_loop()
	generate_title()
	generate_nominees()
	generate_reveal()
	generate_outro()
	generate_effects()


def generate_loop() -> None:
	ns: str = Mem.ctx.project_id
	v: str = f"{ns}.awards.v"

	write_function(f"{ns}:awards/anim/start", f"""
# Frame 1 comes 3 ticks later: an interpolation only plays on an entity the client already tracks, and 1 tick is too short for it.
# Counting from -2 keeps the wait when this runs inside a frame, whose own reschedule of 1t replaces any other.
scoreboard players set #t {v} -2
schedule function {ns}:awards/anim/frame 1t replace
""")
	write_function(f"{ns}:awards/anim/frame", f"""
function {ns}:awards/anim/tick
execute if score #anim {v} matches 1.. run schedule function {ns}:awards/anim/frame 1t replace
""")
	write_function(f"{ns}:awards/anim/tick", f"""
scoreboard players add #t {v} 1
execute if score #anim {v} matches 1 run function {ns}:awards/anim/title
execute if score #anim {v} matches 2 run function {ns}:awards/anim/nominees
execute if score #anim {v} matches 3 run function {ns}:awards/anim/reveal
execute if score #anim {v} matches 4 run function {ns}:awards/anim/outro
""")
	write_function(f"{ns}:awards/anim/skip", f"""
# Plays the running animation to its end within this tick, with no interpolation left for the client to play
function {ns}:awards/anim/tick
execute if score #anim {v} matches 1.. run return run function {ns}:awards/anim/skip
execute as @e[tag={ns}.awards.ui,type=!mannequin] run data merge entity @s {{interpolation_duration:0}}
""")


def generate_title() -> None:
	ns: str = Mem.ctx.project_id
	t: str = f"{ns}.awards"
	v: str = f"{t}.v"

	write_function(f"{ns}:awards/anim/title", f"""
# The backdrop and the frame open, the title drops in while it fades in, the divider grows from the middle, then the description rises in
execute if score #t {v} matches 1 as @e[tag={t}.backdrop] run function {ns}:awards/fx/unfold {{a:1,d:8}}
execute if score #t {v} matches 1 as @e[tag={t}.frame] run data merge entity @s {{start_interpolation:0,interpolation_duration:10,transformation:{{translation:[-6.6f,0f,0f],scale:[13f,0.025f,0.01f]}}}}
execute if score #t {v} matches 8 as @e[tag={t}.title] run function {ns}:awards/fx/fade {{o:127b,d:3,a:1,by:-84}}
execute if score #t {v} matches 11 as @e[tag={t}.title] run function {ns}:awards/fx/fade {{o:-128b,d:0,a:1,by:0}}
execute if score #t {v} matches 12 as @e[tag={t}.title] run function {ns}:awards/fx/fade {{o:-1b,d:5,a:1,by:-36}}
execute if score #t {v} matches 10 as @e[tag={t}.divider] run data merge entity @s {{start_interpolation:0,interpolation_duration:12,transformation:{{translation:[-3.5f,0f,0f],scale:[7f,0.03f,0.01f]}}}}
execute if score #t {v} matches 13 as @e[tag={t}.desc] run function {ns}:awards/fx/fade {{o:127b,d:3,a:1,by:56}}
execute if score #t {v} matches 16 as @e[tag={t}.desc] run function {ns}:awards/fx/fade {{o:-128b,d:0,a:1,by:0}}
execute if score #t {v} matches 17 as @e[tag={t}.desc] run function {ns}:awards/fx/fade {{o:-1b,d:5,a:1,by:24}}
execute if score #t {v} matches 24.. run scoreboard players set #anim {v} 0
""")


def generate_nominees() -> None:
	ns: str = Mem.ctx.project_id
	t: str = f"{ns}.awards"
	v: str = f"{t}.v"

	write_function(f"{ns}:awards/anim/nominees", f"""
# Row r starts at frame 1 + 4r, top row first: its rail grows from the left while its name fades in
execute as @e[tag={t}.unfold] run function {ns}:awards/anim/nominee
scoreboard players operation #end {v} = #k {v}
scoreboard players operation #end {v} *= #4 {v}
scoreboard players add #end {v} 4
execute if score #t {v} > #end {v} run scoreboard players set #anim {v} 0
""")
	write_function(f"{ns}:awards/anim/nominee", f"""
# Frame of the row's own animation, from 0: the rail grows while the name slides in from the left
scoreboard players operation #d {v} = @s {t}.row
scoreboard players operation #d {v} *= #-4 {v}
scoreboard players operation #d {v} += #t {v}
scoreboard players remove #d {v} 1
execute if score #d {v} matches 0 if entity @s[tag={t}.rail] run return run function {ns}:awards/fx/unfold {{a:0,d:6}}
execute if score #d {v} matches 0 run return run function {ns}:awards/fx/fade {{o:127b,d:3,a:0,by:420}}
execute if score #d {v} matches 3 if entity @s[tag={t}.name] run return run function {ns}:awards/fx/fade {{o:-128b,d:0,a:0,by:0}}
execute if score #d {v} matches 4 if entity @s[tag={t}.name] run function {ns}:awards/fx/fade {{o:-1b,d:4,a:0,by:180}}
""")


def generate_reveal() -> None:
	ns: str = Mem.ctx.project_id
	t: str = f"{ns}.awards"
	v: str = f"{t}.v"

	write_function(f"{ns}:awards/anim/reveal", f"""
# The percentages fade in on frames 1 to 4, frames 5 to 34 grow every bar along the ease-out curve while its percentage counts up,
# frame 35 crowns the winner. The fade comes first since each growth frame restarts the label's interpolation.
execute if score #t {v} matches 1 as @e[tag={t}.pct] run function {ns}:awards/fx/fade {{o:127b,d:3,a:0,by:0}}
execute if score #t {v} matches 4 as @e[tag={t}.pct] run function {ns}:awards/fx/fade {{o:-128b,d:0,a:0,by:0}}
scoreboard players operation #g {v} = #t {v}
execute store result storage {ns}:awards temp.at.t int 1 run scoreboard players remove #g {v} 4
execute if score #g {v} matches 1..30 run function {ns}:awards/anim/grow with storage {ns}:awards temp.at
execute if score #t {v} matches 35 run function {ns}:awards/anim/winner
execute if score #t {v} matches 37 as @e[tag={t}.shine] run function {ns}:awards/fx/shine_sweep
execute if score #t {v} matches 44 as @e[tag={t}.shine] run data merge entity @s {{background:16777215,start_interpolation:0,interpolation_duration:3}}
execute if score #t {v} matches 48 run kill @e[tag={t}.shine]
execute if score #t {v} matches 36 as @e[tag={t}.mannequin] run attribute @s minecraft:scale base set 0.35
execute if score #t {v} matches 37 as @e[tag={t}.mannequin] run attribute @s minecraft:scale base set 0.65
execute if score #t {v} matches 38 as @e[tag={t}.mannequin] run attribute @s minecraft:scale base set 0.9
execute if score #t {v} matches 39 as @e[tag={t}.mannequin] run attribute @s minecraft:scale base set 1.08
execute if score #t {v} matches 40 as @e[tag={t}.mannequin] run attribute @s minecraft:scale base set 1.04
execute if score #t {v} matches 41 as @e[tag={t}.mannequin] run attribute @s minecraft:scale base set 1.0
execute if score #t {v} matches 40 as @e[tag={t}.mannequin] at @s run particle minecraft:end_rod ~ ~1.2 ~ 0.35 0.7 0.35 0.02 12 force
execute if score #t {v} matches 49.. run scoreboard players set #anim {v} 0
""")
	write_function(f"{ns}:awards/anim/grow", f"""
$execute store result score #e {v} run data get storage {ns}:awards ease[$(t)]
execute as @e[tag={t}.bar] run function {ns}:awards/fx/bar
execute as @e[tag={t}.pct] run function {ns}:awards/fx/pct
""")
	write_function(f"{ns}:awards/anim/winner", f"""
# The winner's bar glows gold under a light sweep and its texts turn gold, the other texts dim smoothly, then the mannequins pop on the podium
execute as @e[tag={t}.bar,tag={t}.win] run data merge entity @s {{Glowing:1b,glow_color_override:16765514}}
execute as @e[tag={t}.bar,tag={t}.win] at @s run function {ns}:awards/fx/shine
execute as @e[tag={t}.name,tag={t}.win] run data modify entity @s text.extra[-3].color set value "#FFD24A"
execute as @e[tag={t}.name,tag={t}.win] run data modify entity @s text.extra[-3].bold set value 1b
execute as @e[tag={t}.pct,tag={t}.win] run data modify entity @s text.extra[0].color set value "#FFD24A"
execute as @e[tag={t}.name,tag=!{t}.win] run function {ns}:awards/fx/fade {{o:-106b,d:8,a:0,by:0}}
execute as @e[tag={t}.pct,tag=!{t}.win] run function {ns}:awards/fx/fade {{o:-106b,d:8,a:0,by:0}}
execute if entity @n[type=marker,tag={t}.podium] run function {ns}:awards/build/mannequins
""")


def generate_outro() -> None:
	ns: str = Mem.ctx.project_id
	t: str = f"{ns}.awards"
	v: str = f"{t}.v"

	write_function(f"{ns}:awards/anim/outro", f"""
# A cascade: the names slide back left and the percentages right as they fade, clear of the bars retracting between them,
# then the backdrop folds and the mannequins shrink away
execute if score #t {v} matches 1 as @e[tag={t}.ui,type=block_display,tag=!{t}.divider,tag=!{t}.frame] run function {ns}:awards/fx/retract
execute if score #t {v} matches 1 as @e[tag={t}.name] run function {ns}:awards/fx/fade {{o:-128b,d:3,a:0,by:-350}}
execute if score #t {v} matches 1 as @e[tag={t}.pct] run function {ns}:awards/fx/fade {{o:-128b,d:3,a:0,by:350}}
execute if score #t {v} matches 4 as @e[tag={t}.name] run function {ns}:awards/fx/fade {{o:127b,d:0,a:0,by:0}}
execute if score #t {v} matches 4 as @e[tag={t}.pct] run function {ns}:awards/fx/fade {{o:127b,d:0,a:0,by:0}}
execute if score #t {v} matches 5 as @e[tag={t}.name] run function {ns}:awards/fx/fade {{o:4b,d:3,a:0,by:-150}}
execute if score #t {v} matches 5 as @e[tag={t}.pct] run function {ns}:awards/fx/fade {{o:4b,d:3,a:0,by:150}}
execute if score #t {v} matches 3 as @e[tag={t}.title] run function {ns}:awards/fx/fade {{o:-128b,d:3,a:1,by:150}}
execute if score #t {v} matches 3 as @e[tag={t}.desc] run function {ns}:awards/fx/fade {{o:-128b,d:3,a:1,by:150}}
execute if score #t {v} matches 6 as @e[tag={t}.title] run function {ns}:awards/fx/fade {{o:127b,d:0,a:1,by:0}}
execute if score #t {v} matches 6 as @e[tag={t}.desc] run function {ns}:awards/fx/fade {{o:127b,d:0,a:1,by:0}}
execute if score #t {v} matches 7 as @e[tag={t}.title] run function {ns}:awards/fx/fade {{o:4b,d:3,a:1,by:60}}
execute if score #t {v} matches 7 as @e[tag={t}.desc] run function {ns}:awards/fx/fade {{o:4b,d:3,a:1,by:60}}
execute if score #t {v} matches 3 as @e[tag={t}.divider] run function {ns}:awards/fx/retract
execute if score #t {v} matches 5 as @e[tag={t}.frame] run function {ns}:awards/fx/retract
execute if score #t {v} matches 9 as @e[tag={t}.backdrop] run data merge entity @s {{transformation:{{scale:[104f,0f,1f]}},start_interpolation:0,interpolation_duration:6}}
execute if score #t {v} matches 1 as @e[tag={t}.mannequin] run attribute @s minecraft:scale base set 0.7
execute if score #t {v} matches 2 as @e[tag={t}.mannequin] run attribute @s minecraft:scale base set 0.35
execute if score #t {v} matches 3 at @e[tag={t}.mannequin] run particle minecraft:poof ~ ~0.4 ~ 0.25 0.3 0.25 0.02 20 force
execute if score #t {v} matches 3 run kill @e[tag={t}.mannequin]
execute if score #t {v} matches 16 run function {ns}:awards/anim/outro_end
""")
	write_function(f"{ns}:awards/anim/outro_end", f"""
# The end card's outro closes the panel, any other one moves on to the next award
execute if score #step {v} matches 4 run return run function {ns}:awards/clear
function {ns}:awards/clear
scoreboard players add #award {v} 1
function {ns}:awards/show_current
""")


def generate_effects() -> None:
	ns: str = Mem.ctx.project_id
	t: str = f"{ns}.awards"
	v: str = f"{t}.v"

	write_function(f"{ns}:awards/fx/fade", f"""
# Brings the text opacity of @s to $(o) while moving it $(by) thousandths of a block along axis $(a), over $(d) ticks.
# The client blends the signed byte, so a fade across 127 and -128 (alpha 128) is cut in two halves with an instant step between them,
# and a slide spread over both halves, most of it in the first, eases out.
$scoreboard players set #by {v} $(by)
$execute store result score #x {v} run data get entity @s transformation.translation[$(a)] 1000
scoreboard players operation #x {v} += #by {v}
$execute store result entity @s transformation.translation[$(a)] float 0.001 run scoreboard players get #x {v}
$data merge entity @s {{text_opacity:$(o),start_interpolation:0,interpolation_duration:$(d)}}
""")
	write_function(f"{ns}:awards/fx/unfold", f"""
# Opens @s along axis $(a) to its full size {t}.sy (thousandths) over $(d) ticks
$execute store result entity @s transformation.scale[$(a)] float 0.001 run scoreboard players get @s {t}.sy
$data merge entity @s {{start_interpolation:0,interpolation_duration:$(d)}}
""")
	write_function(f"{ns}:awards/fx/retract", f"""
# Bars and rails shrink to their left end, the centered divider and frame lines to their middle, flat in both directions so no edge stays drawn
execute unless entity @s[tag=!{t}.divider,tag=!{t}.frame] run data modify entity @s transformation.translation[0] set value 0f
data modify entity @s transformation.scale[0] set value 0f
data modify entity @s transformation.scale[1] set value 0f
data merge entity @s {{start_interpolation:0,interpolation_duration:6}}
""")
	write_function(f"{ns}:awards/fx/bar", f"""
# Width = full width x ease, never under 0.02 block so a 0 % still shows a sliver
scoreboard players operation #w {v} = @s {t}.wmax
scoreboard players operation #w {v} *= #e {v}
scoreboard players operation #w {v} /= #1000 {v}
execute if score #w {v} matches ..19 run scoreboard players set #w {v} 20
execute store result entity @s transformation.scale[0] float 0.001 run scoreboard players get #w {v}
# 3 ticks rather than 1: the client starts a blend on its own tick, which drifts against the server's, so two updates can land in one client tick
data merge entity @s {{start_interpolation:0,interpolation_duration:3}}
""")
	write_function(f"{ns}:awards/fx/pct", f"""
# Follows the end of its bar and counts up to its percentage on the same curve
scoreboard players operation #w {v} = @s {t}.wmax
scoreboard players operation #w {v} *= #e {v}
scoreboard players operation #w {v} /= #1000 {v}
execute if score #w {v} matches ..19 run scoreboard players set #w {v} 20
scoreboard players operation #w {v} += @s {t}.ofs
execute store result entity @s transformation.translation[0] float 0.001 run scoreboard players get #w {v}
scoreboard players operation #p {v} = @s {t}.pct
scoreboard players operation #p {v} *= #e {v}
scoreboard players operation #p {v} /= #1000 {v}
execute store result storage {ns}:awards temp.at.p int 1 run scoreboard players get #p {v}
function {ns}:awards/fx/pct_text with storage {ns}:awards temp.at
data merge entity @s {{text_opacity:-1b,start_interpolation:0,interpolation_duration:3}}
""")
	write_function(f"{ns}:awards/fx/pct_text", """
# The empty root keeps the spacer line out of the bold style, so it stays 40 px wide
$data modify entity @s text set value ["",{text:"$(p) %",color:"white",bold:true},"\\n","          "]
""")
	write_function(f"{ns}:awards/fx/shine", f"""
# A clear band of light over the start of the winner's bar @s, which fx/shine_sweep then slides to the bar's end.
# It is a space's background (5 px wide from 2 px left of the entity, 10 px tall), 0.25 by 0.42 blocks at this scale.
summon text_display ~ ~ ~ {{Tags:["{t}.ui","{t}.new","{t}.shine"],text:" ",background:16777215,transformation:{{translation:[0.1f,-0.03f,0.035f],left_rotation:[0f,0f,0f,1f],scale:[2f,1.68f,1f],right_rotation:[0f,0f,0f,1f]}}}}
scoreboard players operation @e[tag={t}.new,tag={t}.shine] {t}.wmax = @s {t}.wmax
scoreboard players remove @e[tag={t}.new,tag={t}.shine] {t}.wmax 150
function {ns}:awards/build/finish
""")
	write_function(f"{ns}:awards/fx/shine_sweep", f"""
# The band brightens to a translucent white while it crosses the bar
execute store result entity @s transformation.translation[0] float 0.001 run scoreboard players get @s {t}.wmax
data merge entity @s {{background:-1862270977,start_interpolation:0,interpolation_duration:10}}
""")

