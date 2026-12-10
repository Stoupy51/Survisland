
#> survisland:awards/menu/entries
#
# @executed	as the player & at current position
#
# @within	survisland:awards/menu/open
#			survisland:awards/menu/entries
#

execute unless data storage survisland:awards temp.left[0] run return 0
execute store result storage survisland:awards temp.at.i int 1 run scoreboard players add #i survisland.awards.v 1
function survisland:awards/menu/entry with storage survisland:awards temp.at
data modify storage survisland:awards temp.menu[-1].label.text set from storage survisland:awards temp.left[0].title
data modify storage survisland:awards temp.menu[-1].tooltip[1].text set from storage survisland:awards temp.left[0].desc
data modify storage survisland:awards temp.rows set from storage survisland:awards temp.left[0].rows
function survisland:awards/menu/nominees
data remove storage survisland:awards temp.left[0]
function survisland:awards/menu/entries

