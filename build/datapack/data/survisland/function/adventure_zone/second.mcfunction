
#> survisland:adventure_zone/second
#
# @within	survisland:second
#			survisland:v2.10.0/second
#
# @executed			default context
# 
# @description		Function executed every second to manage the adventure zone :
# 				- Change game mode to adventure when a player enter the zone
# 				- Change game mode to survival when a player leave the zone
#

# Players in one of the boxes added by command (see survisland:adventure_zone/add)
tag @a remove survisland.in_box
data modify storage survisland:main zones_left set from storage survisland:main adventure_zones
execute if data storage survisland:main zones_left[0] run function survisland:adventure_zone/check_next

# Enter the adventure zone
execute as @a[tag=survisland.in_box,gamemode=!spectator,tag=!survisland.in_adv_zone] run function survisland:adventure_zone/enter
execute at @e[type=marker,tag=survisland.medium_adventure_zone] as @a[gamemode=!spectator,tag=!survisland.in_adv_zone,distance=..250] run function survisland:adventure_zone/enter
execute at @e[type=marker,tag=survisland.moderate_adventure_zone] as @a[gamemode=!spectator,tag=!survisland.in_adv_zone,distance=..15] run function survisland:adventure_zone/enter
execute at @e[type=marker,tag=survisland.small_adventure_zone] as @a[gamemode=!spectator,tag=!survisland.in_adv_zone,distance=..5] run function survisland:adventure_zone/enter

# Leave the adventure zone
execute as @a[tag=survisland.in_adv_zone,tag=!survisland.in_box] at @s unless entity @e[type=marker,tag=survisland.medium_adventure_zone,distance=..250] unless entity @e[type=marker,tag=survisland.small_adventure_zone,distance=..5] unless entity @e[type=marker,tag=survisland.moderate_adventure_zone,distance=..15] run function survisland:adventure_zone/leave

