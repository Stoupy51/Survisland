
#> survisland:awards/anim/nominee
#
# @executed	as @e[tag=survisland.awards.unfold]
#
# @within	survisland:awards/anim/nominees [ as @e[tag=survisland.awards.unfold] ]
#

# Frame of the row's own animation, from 0: the rail grows while the name slides in from the left
scoreboard players operation #d survisland.awards.v = @s survisland.awards.row
scoreboard players operation #d survisland.awards.v *= #-4 survisland.awards.v
scoreboard players operation #d survisland.awards.v += #t survisland.awards.v
scoreboard players remove #d survisland.awards.v 1

execute if score #d survisland.awards.v matches 0 if entity @s[tag=survisland.awards.rail] run return run function survisland:awards/fx/unfold {a:0,d:6}
execute if score #d survisland.awards.v matches 0 run return run function survisland:awards/fx/fade {o:127b,d:3,a:0,by:420}
execute if score #d survisland.awards.v matches 3 if entity @s[tag=survisland.awards.name] run return run function survisland:awards/fx/fade {o:-128b,d:0,a:0,by:0}
execute if score #d survisland.awards.v matches 4 if entity @s[tag=survisland.awards.name] run function survisland:awards/fx/fade {o:-1b,d:4,a:0,by:180}

