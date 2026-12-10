
#> survisland:awards/show
#
# @executed	as the player & at current position
#
# @within	string in survisland:awards/show {i:0}
#			survisland:awards/show_current with storage survisland:awards temp.at
#			survisland:awards/menu/goto with storage survisland:awards temp.goto
#
# @args		i (int)
#

# Starts the award of index $(i) on its title card: function survisland:awards/show {i:0}
# Past the last award, the card says "Fin" and stays: step 4 is the end, which next leaves alone and prev leaves for the last award
function survisland:awards/setup
function survisland:awards/clear
execute unless entity @n[type=marker,tag=survisland.awards.anchor] run return run tellraw @a {text:"Place d'abord le panneau : /function survisland:awards/place/panel",color:"red"}
$scoreboard players set #award survisland.awards.v $(i)
data modify storage survisland:awards temp.award set value {title:"Fin",desc:"",dlines:3,top:3.34f}
$data modify storage survisland:awards temp.award set from storage survisland:awards data.awards[$(i)]
function survisland:awards/build/layout
function survisland:awards/build/header with storage survisland:awards temp.L
scoreboard players set #step survisland.awards.v 1
$execute unless data storage survisland:awards data.awards[$(i)] run scoreboard players set #step survisland.awards.v 4
scoreboard players set #anim survisland.awards.v 1
function survisland:awards/anim/start

