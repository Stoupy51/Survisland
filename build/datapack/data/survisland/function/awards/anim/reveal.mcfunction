
#> survisland:awards/anim/reveal
#
# @within	survisland:awards/anim/tick
#

# The percentages fade in on frames 1 to 4, frames 5 to 34 grow every bar along the ease-out curve while its percentage counts up,
# frame 35 crowns the winner. The fade comes first since each growth frame restarts the label's interpolation.
execute if score #t survisland.awards.v matches 1 as @e[tag=survisland.awards.pct] run function survisland:awards/fx/fade {o:127b,d:3,a:0,by:0}
execute if score #t survisland.awards.v matches 4 as @e[tag=survisland.awards.pct] run function survisland:awards/fx/fade {o:-128b,d:0,a:0,by:0}
scoreboard players operation #g survisland.awards.v = #t survisland.awards.v
execute store result storage survisland:awards temp.at.t int 1 run scoreboard players remove #g survisland.awards.v 4
execute if score #g survisland.awards.v matches 1..30 run function survisland:awards/anim/grow with storage survisland:awards temp.at
execute if score #t survisland.awards.v matches 35 run function survisland:awards/anim/winner
execute if score #t survisland.awards.v matches 37 as @e[tag=survisland.awards.shine] run function survisland:awards/fx/shine_sweep
execute if score #t survisland.awards.v matches 44 as @e[tag=survisland.awards.shine] run data merge entity @s {background:16777215,start_interpolation:0,interpolation_duration:3}
execute if score #t survisland.awards.v matches 48 run kill @e[tag=survisland.awards.shine]
execute if score #t survisland.awards.v matches 36 as @e[tag=survisland.awards.mannequin] run attribute @s minecraft:scale base set 0.35
execute if score #t survisland.awards.v matches 37 as @e[tag=survisland.awards.mannequin] run attribute @s minecraft:scale base set 0.65
execute if score #t survisland.awards.v matches 38 as @e[tag=survisland.awards.mannequin] run attribute @s minecraft:scale base set 0.9
execute if score #t survisland.awards.v matches 39 as @e[tag=survisland.awards.mannequin] run attribute @s minecraft:scale base set 1.08
execute if score #t survisland.awards.v matches 40 as @e[tag=survisland.awards.mannequin] run attribute @s minecraft:scale base set 1.04
execute if score #t survisland.awards.v matches 41 as @e[tag=survisland.awards.mannequin] run attribute @s minecraft:scale base set 1.0
execute if score #t survisland.awards.v matches 40 as @e[tag=survisland.awards.mannequin] at @s run particle minecraft:end_rod ~ ~1.2 ~ 0.35 0.7 0.35 0.02 12 force
execute if score #t survisland.awards.v matches 49.. run scoreboard players set #anim survisland.awards.v 0

