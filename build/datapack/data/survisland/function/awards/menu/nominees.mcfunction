
#> survisland:awards/menu/nominees
#
# @executed	as the player & at current position
#
# @within	survisland:awards/menu/entries
#			survisland:awards/menu/nominees
#

execute unless data storage survisland:awards temp.rows[0] run return 0
data modify storage survisland:awards temp.menu[-1].tooltip append value "\n- "
data modify storage survisland:awards temp.menu[-1].tooltip append from storage survisland:awards temp.rows[0].name
data remove storage survisland:awards temp.rows[0]
function survisland:awards/menu/nominees

