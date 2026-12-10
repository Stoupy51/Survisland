
#> survisland:awards/build/mannequin
#
# @within	survisland:awards/build/mannequin_loop with storage survisland:awards temp.h
#
# @args		u (unknown)
#			mc (unknown)
#

$execute at @n[type=marker,tag=survisland.awards.podium] rotated as @n[type=marker,tag=survisland.awards.podium] positioned ^$(u) ^ ^ run summon mannequin ~ ~ ~ {Tags:["survisland.awards.ui","survisland.awards.mannequin","survisland.awards.newm"],profile:{name:"$(mc)"},hide_description:1b,immovable:1b,Invulnerable:1b,NoGravity:1b,Glowing:1b,attributes:[{id:"minecraft:scale",base:0.0625d}]}
execute as @e[tag=survisland.awards.newm] run data modify entity @s Rotation set from entity @n[type=marker,tag=survisland.awards.podium] Rotation
team join survisland.awards.gold @e[tag=survisland.awards.newm]
execute at @e[tag=survisland.awards.newm] run particle minecraft:poof ~ ~0.8 ~ 0.3 0.5 0.3 0.03 35 force
execute at @e[tag=survisland.awards.newm] run particle minecraft:totem_of_undying ~ ~1 ~ 0.2 0.4 0.2 0.45 45 force
execute at @e[tag=survisland.awards.newm] run particle minecraft:dust{color:[1.0,0.82,0.29],scale:1.4} ~ ~1 ~ 0.4 0.8 0.4 0 40 force
tag @e[tag=survisland.awards.newm] remove survisland.awards.newm

