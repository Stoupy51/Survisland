
#> survisland:moving_structure/place/s17_small_cage
#
# @within	string in survisland:moving_structure/place/s17_small_cage {x:-280,y:134,z:104,duration:80,is_auto:1}
#
# @args		x (int)
#			y (int)
#			z (int)
#			duration (int)
#			is_auto (int)
#

## /function survisland:moving_structure/place/s17_small_cage {x:-280,y:134,z:104,duration:80,is_auto:1}
scoreboard players add #next_id survisland.id 1

# Temporary tag
tag @e[type=block_display] add survisland.old

# Summon block displays
execute align xyz run summon block_display ~ ~-1 ~ {block_state:{id:"minecraft:red_mushroom_block"}}
execute align xyz run summon block_display ~1 ~-1 ~ {block_state:{id:"minecraft:brown_mushroom_block"}}
execute align xyz run summon block_display ~-1 ~-1 ~ {block_state:{id:"minecraft:brown_mushroom_block"}}
execute align xyz run summon block_display ~ ~-1 ~1 {block_state:{id:"minecraft:brown_mushroom_block"}}
execute align xyz run summon block_display ~ ~-1 ~-1 {block_state:{id:"minecraft:brown_mushroom_block"}}
execute align xyz run summon block_display ~1 ~ ~ {block_state:{id:"minecraft:cobblestone_wall"}}
execute align xyz run summon block_display ~-1 ~ ~ {block_state:{id:"minecraft:cobblestone_wall"}}
execute align xyz run summon block_display ~ ~ ~1 {block_state:{id:"minecraft:cobblestone_wall"}}
execute align xyz run summon block_display ~ ~ ~-1 {block_state:{id:"minecraft:cobblestone_wall"}}
execute align xyz run summon block_display ~1 ~1 ~ {block_state:{id:"minecraft:iron_bars"}}
execute align xyz run summon block_display ~-1 ~1 ~ {block_state:{id:"minecraft:iron_bars"}}
execute align xyz run summon block_display ~ ~1 ~1 {block_state:{id:"minecraft:iron_bars"}}
execute align xyz run summon block_display ~ ~1 ~-1 {block_state:{id:"minecraft:iron_bars"}}
execute align xyz run summon block_display ~1 ~2 ~ {block_state:{id:"minecraft:iron_bars"}}
execute align xyz run summon block_display ~-1 ~2 ~ {block_state:{id:"minecraft:iron_bars"}}
execute align xyz run summon block_display ~ ~2 ~1 {block_state:{id:"minecraft:iron_bars"}}
execute align xyz run summon block_display ~ ~2 ~-1 {block_state:{id:"minecraft:iron_bars"}}
execute align xyz run summon block_display ~1 ~3 ~ {block_state:{id:"minecraft:andesite_stairs",properties:{facing:"west"}}}
execute align xyz run summon block_display ~-1 ~3 ~ {block_state:{id:"minecraft:andesite_stairs",properties:{facing:"east"}}}
execute align xyz run summon block_display ~ ~3 ~1 {block_state:{id:"minecraft:andesite_stairs",properties:{facing:"north"}}}
execute align xyz run summon block_display ~ ~3 ~-1 {block_state:{id:"minecraft:andesite_stairs",properties:{facing:"south"}}}
execute align xyz run summon block_display ~ ~3 ~ {block_state:{id:"minecraft:andesite_slab",properties:{type:"top"}}}
execute align xyz run summon block_display ~ ~4 ~ {block_state:{id:"minecraft:birch_slab"}}
tag @e[type=block_display,tag=!survisland.old] add survisland.s17_small_cage
tag @e[type=block_display,tag=!survisland.old] add survisland.moving_structure
scoreboard players operation @e[type=block_display,tag=!survisland.old] survisland.id = #next_id survisland.id

# Summon the controller marker
$data modify storage survisland:temp moving_structure set value {Tags:["survisland.s17_small_cage"],destination:[$(x),$(y),$(z)],duration:$(duration),is_auto:$(is_auto)}
execute align xyz positioned ~.5 ~ ~.5 summon marker run function survisland:moving_structure/place/_on_new

# Remove old block displays tag
tag @e[type=block_display,tag=survisland.old] remove survisland.old

