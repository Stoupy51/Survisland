
#> survisland:v2.10.0/tick
#
# @within	survisland:v2.10.0/load/tick_verification
#

# Timers
scoreboard players add #second survisland.data 1
scoreboard players add #minute survisland.data 1
execute if score #second survisland.data matches 20.. run function survisland:v2.10.0/second
execute if score #minute survisland.data matches 1201.. run function survisland:v2.10.0/minute


# Custom Keep Inventory System
execute as @a[scores={survisland.deathCount=1..}] at @s run function survisland:keep_inventory/player_died

# Moving Structure
execute as @e[type=marker,tag=survisland.moving_structure] at @s run function survisland:moving_structure/tick

# Fart (BECAUSE FARTS ARE FUNNY XDDDDD LOL)
execute as @a[tag=survisland.can_fart,tag=!survisland.farted,predicate=survisland:is_sneaking] at @s run function survisland:utils/fart
tag @a[tag=survisland.farted,predicate=!survisland:is_sneaking] remove survisland.farted

# Coord stick: swap hands key
execute as @a if items entity @s weapon.offhand *[custom_data~{survisland:{coord_stick:true}}] unless items entity @s weapon.mainhand *[custom_data~{survisland:{coord_stick:true}}] at @s run function survisland:utils/coord_stick_swap

