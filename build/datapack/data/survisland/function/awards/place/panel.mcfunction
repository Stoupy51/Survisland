
#> survisland:awards/place/panel
#
# @within	string in survisland:awards/show
#

# Run where the bottom middle of the panel goes, looking at the audience: the panel faces where you look
function survisland:awards/setup
kill @e[type=marker,tag=survisland.awards.anchor]
summon marker ~ ~ ~ {Tags:["survisland.awards.anchor"]}
data modify entity @n[type=marker,tag=survisland.awards.anchor] Rotation set from entity @s Rotation
data modify entity @n[type=marker,tag=survisland.awards.anchor] Rotation[1] set value 0f
tellraw @s {text:"Panneau des awards placé ici, face à la direction de ton regard.",color:"green"}

