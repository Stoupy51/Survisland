
#> survisland:awards/setup
#
# @executed	as the player & at current position
#
# @within	survisland:awards/show
#			survisland:awards/place/panel
#			survisland:awards/menu/open
#

# Objectives, constants, bar colors, the ease-out curve of the reveal, and the team that outlines the winners' mannequins in gold
scoreboard objectives add survisland.awards.v dummy
scoreboard objectives add survisland.awards.row dummy
scoreboard objectives add survisland.awards.pct dummy
scoreboard objectives add survisland.awards.sy dummy
scoreboard objectives add survisland.awards.wmax dummy
scoreboard objectives add survisland.awards.ofs dummy
team add survisland.awards.gold
team modify survisland.awards.gold color gold
scoreboard players set #4 survisland.awards.v 4
scoreboard players set #-4 survisland.awards.v -4
scoreboard players set #-550 survisland.awards.v -550
scoreboard players set #1000 survisland.awards.v 1000
data modify storage survisland:awards temp.colors set value ["light_blue_concrete","lime_concrete","orange_concrete","magenta_concrete","cyan_concrete","pink_concrete","purple_concrete","red_concrete","blue_concrete","green_concrete"]
data modify storage survisland:awards ease set value [0,97,187,271,349,421,488,549,606,657,704,746,784,818,848,875,898,919,936,951,963,973,981,987,992,995,998,999,1000,1000,1000]
execute unless score #award survisland.awards.v matches 0.. run scoreboard players set #award survisland.awards.v 0

