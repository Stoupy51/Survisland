
#> survisland:awards/menu/open
#
# @executed	as the player & at current position
#
# @within	survisland:awards/menu/dropped
#

execute unless data storage survisland:awards data.awards[0] run return run tellraw @s {text:"Aucun award chargé : lance d'abord la commande du script.",color:"red"}
function survisland:awards/setup
data modify storage survisland:awards temp.menu set value []
data modify storage survisland:awards temp.left set from storage survisland:awards data.awards
scoreboard players set #i survisland.awards.v 0
function survisland:awards/menu/entries
scoreboard players enable @s survisland.awards.goto
function survisland:awards/menu/show with storage survisland:awards temp

