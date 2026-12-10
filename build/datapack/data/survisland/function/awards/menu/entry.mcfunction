
#> survisland:awards/menu/entry
#
# @executed	as the player & at current position
#
# @within	survisland:awards/menu/entries with storage survisland:awards temp.at
#
# @args		i (unknown)
#

# Buttons of 130 px rather than the default 150 keep the three columns on screen in a small window
$data modify storage survisland:awards temp.menu append value {width:130,label:{text:""},tooltip:["",{text:"",color:"gray"},{text:"\n\nNominés :",color:"gold"}],action:{type:"run_command",command:"trigger survisland.awards.goto set $(i)"}}

