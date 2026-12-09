
#> survisland:awards/fx/shine
#
# @executed	as @e[tag=...] & at @s
#
# @within	survisland:awards/anim/winner [ as @e[tag=...] & at @s ]
#

# A clear band of light over the start of the winner's bar @s, which fx/shine_sweep then slides to the bar's end.
# It is a space's background (5 px wide from 2 px left of the entity, 10 px tall), 0.25 by 0.42 blocks at this scale.
summon text_display ~ ~ ~ {Tags:["survisland.awards.ui","survisland.awards.new","survisland.awards.shine"],text:" ",background:16777215,transformation:{translation:[0.1f,-0.03f,0.035f],left_rotation:[0f,0f,0f,1f],scale:[2f,1.68f,1f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players operation @e[tag=survisland.awards.new,tag=survisland.awards.shine] survisland.awards.wmax = @s survisland.awards.wmax
scoreboard players remove @e[tag=survisland.awards.new,tag=survisland.awards.shine] survisland.awards.wmax 150
function survisland:awards/build/finish

