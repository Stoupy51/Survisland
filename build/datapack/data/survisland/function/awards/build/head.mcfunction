
#> survisland:awards/build/head
#
# @executed	as the player & at current position
#
# @within	survisland:awards/build/heads with storage survisland:awards temp.h
#
# @args		mc (unknown)
#

$data modify storage survisland:awards temp.R.text append value {object:"player",player:{name:"$(mc)"}}
data modify storage survisland:awards temp.R.text append value " "

