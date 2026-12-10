
#> survisland:awards/menu/dropped
#
# @executed	as the player & at current position
#
# @within	advancement survisland:awards_dropped
#

advancement revoke @s only survisland:awards_dropped
scoreboard players reset @s survisland.awards.drop
execute as @e[type=item,distance=..4] if items entity @s contents *[custom_data~{survisland:{awards_remote:true}}] run tag @s add survisland.awards.dropped
execute unless entity @n[type=item,tag=survisland.awards.dropped] run return fail
# Back in the hand it left, or picked up again at once when it was thrown from the inventory
execute unless items entity @s weapon.mainhand * run item replace entity @s weapon.mainhand from entity @n[type=item,tag=survisland.awards.dropped] contents
execute if items entity @s weapon.mainhand *[custom_data~{survisland:{awards_remote:true}}] run kill @e[type=item,tag=survisland.awards.dropped]
execute as @e[type=item,tag=survisland.awards.dropped] run data merge entity @s {PickupDelay:0s,Tags:[]}
tp @e[type=item,tag=survisland.awards.dropped] @s
function survisland:awards/menu/open

