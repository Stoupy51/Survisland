
#> survisland:awards/anim/winner
#
# @within	survisland:awards/anim/reveal
#

# The winner's bar glows gold under a light sweep and its texts turn gold, the other texts dim smoothly, then the mannequins pop on the podium
execute as @e[tag=survisland.awards.bar,tag=survisland.awards.win] run data merge entity @s {Glowing:1b,glow_color_override:16765514}
execute as @e[tag=survisland.awards.bar,tag=survisland.awards.win] at @s run function survisland:awards/fx/shine
execute as @e[tag=survisland.awards.name,tag=survisland.awards.win] run data modify entity @s text.extra[-3].color set value "#FFD24A"
execute as @e[tag=survisland.awards.name,tag=survisland.awards.win] run data modify entity @s text.extra[-3].bold set value 1b
execute as @e[tag=survisland.awards.pct,tag=survisland.awards.win] run data modify entity @s text.extra[0].color set value "#FFD24A"
execute as @e[tag=survisland.awards.name,tag=!survisland.awards.win] run function survisland:awards/fx/fade {o:-106b,d:8,a:0,by:0}
execute as @e[tag=survisland.awards.pct,tag=!survisland.awards.win] run function survisland:awards/fx/fade {o:-106b,d:8,a:0,by:0}
execute if entity @n[type=marker,tag=survisland.awards.podium] run function survisland:awards/build/mannequins

