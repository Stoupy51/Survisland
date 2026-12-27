
#> survisland:adventure_zone/check_box
#
# @within	survisland:adventure_zone/check_next
#			survisland:adventure_zone/check_next with storage survisland:main zones_left[0]
#
# @args		dimension (unknown)
#			x (unknown)
#			y (unknown)
#			z (unknown)
#			dx (unknown)
#			dy (unknown)
#			dz (unknown)
#
# @description		Tags the players of one box. Players are always loaded, whatever the chunks of the box.
#

$execute in $(dimension) run tag @a[x=$(x),y=$(y),z=$(z),dx=$(dx),dy=$(dy),dz=$(dz)] add survisland.in_box

