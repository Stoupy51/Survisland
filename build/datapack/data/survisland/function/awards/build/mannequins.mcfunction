
#> survisland:awards/build/mannequins
#
# @within	survisland:awards/anim/winner
#

# One mannequin per player of every winning row, all of them on a tie, 1.1 block apart and centered on the podium
data modify storage survisland:awards temp.heads set value []
data modify storage survisland:awards temp.heads append from storage survisland:awards temp.award.rows[{win:1b}].mcs[]
execute store result score #n survisland.awards.v run data get storage survisland:awards temp.heads
scoreboard players operation #u survisland.awards.v = #n survisland.awards.v
scoreboard players remove #u survisland.awards.v 1
scoreboard players operation #u survisland.awards.v *= #-550 survisland.awards.v
function survisland:awards/build/mannequin_loop

