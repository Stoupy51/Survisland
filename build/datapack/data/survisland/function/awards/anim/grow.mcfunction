
#> survisland:awards/anim/grow
#
# @within	survisland:awards/anim/reveal with storage survisland:awards temp.at
#
# @args		t (unknown)
#

$execute store result score #e survisland.awards.v run data get storage survisland:awards ease[$(t)]
execute as @e[tag=survisland.awards.bar] run function survisland:awards/fx/bar
execute as @e[tag=survisland.awards.pct] run function survisland:awards/fx/pct

