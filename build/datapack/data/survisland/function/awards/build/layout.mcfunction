
#> survisland:awards/build/layout
#
# @executed	as the player & at current position
#
# @within	survisland:awards/show
#

# Heights of the header in thousandths of a block above the anchor, from the rows' top the script computed
execute store result score #k survisland.awards.v run data get storage survisland:awards temp.award.rows
execute store result score #v survisland.awards.v run data get storage survisland:awards temp.award.top 1000
data modify storage survisland:awards temp.L set value {}
data modify storage survisland:awards temp.L.title set from storage survisland:awards temp.award.title
data modify storage survisland:awards temp.L.desc set from storage survisland:awards temp.award.desc
execute store result storage survisland:awards temp.L.ydesc float 0.001 run scoreboard players add #v survisland.awards.v 350
execute store result score #d survisland.awards.v run data get storage survisland:awards temp.award.dlines 250
scoreboard players operation #v survisland.awards.v += #d survisland.awards.v
execute store result storage survisland:awards temp.L.ydiv float 0.001 run scoreboard players add #v survisland.awards.v 150
execute store result storage survisland:awards temp.L.ytitle float 0.001 run scoreboard players add #v survisland.awards.v 130
# The backdrop runs from 0.15 to 0.03 above the title (0.65 tall); its scale counts lines of 0.25 block
scoreboard players add #v survisland.awards.v 680
execute store result storage survisland:awards temp.L.bsy int 4 run scoreboard players get #v survisland.awards.v
execute store result storage survisland:awards temp.L.ytop float 0.001 run scoreboard players add #v survisland.awards.v 150

