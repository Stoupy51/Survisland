
#> survisland:awards/build/mannequins_of
#
# @within	survisland:awards/build/mannequins with storage survisland:awards temp.at
#
# @args		r (unknown)
#

data modify storage survisland:awards temp.heads set value []
$data modify storage survisland:awards temp.heads set from storage survisland:awards temp.award.rows[$(r)].mcs
execute store result score #n survisland.awards.v run data get storage survisland:awards temp.heads
scoreboard players operation #u survisland.awards.v = #n survisland.awards.v
scoreboard players remove #u survisland.awards.v 1
scoreboard players operation #u survisland.awards.v *= #-550 survisland.awards.v
function survisland:awards/build/mannequin_loop

