
#> survisland:utils/coord_stick_swap
#
# @executed	as @a & at @s
#
# @within	survisland:v2.10.0/tick [ as @a & at @s ]
#

# Swap the hands back, an item display holding the other item meanwhile
summon item_display ~ ~ ~ {Tags:["survisland.swap"]}
item replace entity @e[type=item_display,tag=survisland.swap,limit=1] contents from entity @s weapon.mainhand
item replace entity @s weapon.mainhand from entity @s weapon.offhand
item replace entity @s weapon.offhand from entity @e[type=item_display,tag=survisland.swap,limit=1] contents
kill @e[type=item_display,tag=survisland.swap]

function #bs.view:at_aimed_block {run:"function survisland:utils/relative_again",with:{}}

