
#> survisland:awards/menu/show
#
# @executed	as the player & at current position
#
# @within	survisland:awards/menu/open with storage survisland:awards temp
#
# @args		menu (unknown)
#

$dialog show @s {type:"minecraft:multi_action",title:{text:"Awards",color:"gold",bold:true},columns:3,exit_action:{label:"Fermer"},actions:$(menu)}

