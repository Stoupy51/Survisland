
#> survisland:awards/fx/fade
#
# @executed	as @e[tag=survisland.awards.unfold]
#
# @within	survisland:awards/anim/nominee {o:127b,d:3,a:0,by:420}
#			survisland:awards/anim/nominee {o:-128b,d:0,a:0,by:0}
#			survisland:awards/anim/nominee {o:-1b,d:4,a:0,by:180}
#			survisland:awards/anim/outro {o:-128b,d:3,a:0,by:-350} [ as @e[tag=survisland.awards.name] ]
#			survisland:awards/anim/outro {o:-128b,d:3,a:0,by:350} [ as @e[tag=survisland.awards.pct] ]
#			survisland:awards/anim/outro {o:127b,d:0,a:0,by:0} [ as @e[tag=survisland.awards.name] ]
#			survisland:awards/anim/outro {o:127b,d:0,a:0,by:0} [ as @e[tag=survisland.awards.pct] ]
#			survisland:awards/anim/outro {o:4b,d:3,a:0,by:-150} [ as @e[tag=survisland.awards.name] ]
#			survisland:awards/anim/outro {o:4b,d:3,a:0,by:150} [ as @e[tag=survisland.awards.pct] ]
#			survisland:awards/anim/outro {o:-128b,d:3,a:1,by:150} [ as @e[tag=survisland.awards.title] ]
#			survisland:awards/anim/outro {o:-128b,d:3,a:1,by:150} [ as @e[tag=survisland.awards.desc] ]
#			survisland:awards/anim/outro {o:127b,d:0,a:1,by:0} [ as @e[tag=survisland.awards.title] ]
#			survisland:awards/anim/outro {o:127b,d:0,a:1,by:0} [ as @e[tag=survisland.awards.desc] ]
#			survisland:awards/anim/outro {o:4b,d:3,a:1,by:60} [ as @e[tag=survisland.awards.title] ]
#			survisland:awards/anim/outro {o:4b,d:3,a:1,by:60} [ as @e[tag=survisland.awards.desc] ]
#			survisland:awards/anim/reveal {o:127b,d:3,a:0,by:0} [ as @e[tag=survisland.awards.pct] ]
#			survisland:awards/anim/reveal {o:-128b,d:0,a:0,by:0} [ as @e[tag=survisland.awards.pct] ]
#			survisland:awards/anim/title {o:127b,d:3,a:1,by:-84} [ as @e[tag=survisland.awards.title] ]
#			survisland:awards/anim/title {o:-128b,d:0,a:1,by:0} [ as @e[tag=survisland.awards.title] ]
#			survisland:awards/anim/title {o:-1b,d:5,a:1,by:-36} [ as @e[tag=survisland.awards.title] ]
#			survisland:awards/anim/title {o:127b,d:3,a:1,by:56} [ as @e[tag=survisland.awards.desc] ]
#			survisland:awards/anim/title {o:-128b,d:0,a:1,by:0} [ as @e[tag=survisland.awards.desc] ]
#			survisland:awards/anim/title {o:-1b,d:5,a:1,by:24} [ as @e[tag=survisland.awards.desc] ]
#			survisland:awards/anim/winner {o:-106b,d:8,a:0,by:0} [ as @e[tag=...] ]
#
# @args		by (int)
#			a (int)
#			o (byte)
#			d (int)
#

# Brings the text opacity of @s to $(o) while moving it $(by) thousandths of a block along axis $(a), over $(d) ticks.
# The client blends the signed byte, so a fade across 127 and -128 (alpha 128) is cut in two halves with an instant step between them,
# and a slide spread over both halves, most of it in the first, eases out.
$scoreboard players set #by survisland.awards.v $(by)
$execute store result score #x survisland.awards.v run data get entity @s transformation.translation[$(a)] 1000
scoreboard players operation #x survisland.awards.v += #by survisland.awards.v
$execute store result entity @s transformation.translation[$(a)] float 0.001 run scoreboard players get #x survisland.awards.v
$data merge entity @s {text_opacity:$(o),start_interpolation:0,interpolation_duration:$(d)}

