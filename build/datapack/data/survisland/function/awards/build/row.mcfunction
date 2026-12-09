
#> survisland:awards/build/row
#
# @executed	as the player & at current position
#
# @within	survisland:awards/build/rows with storage survisland:awards temp.at
#
# @args		r (unknown)
#

# Row $(r) of the award, its bar's bottom left corner at (x, y) from the anchor as the script placed it
$data modify storage survisland:awards temp.R set from storage survisland:awards temp.award.rows[$(r)]
$data modify storage survisland:awards temp.R.r set value $(r)
$data modify storage survisland:awards temp.R.color set from storage survisland:awards temp.colors[$(r)]
data modify storage survisland:awards temp.R.x set from storage survisland:awards temp.award.x
data modify storage survisland:awards temp.R.text set value [""]
data modify storage survisland:awards temp.heads set value []
data modify storage survisland:awards temp.heads set from storage survisland:awards temp.R.mcs
function survisland:awards/build/heads
execute if data storage survisland:awards temp.award{layout:"above"} run function survisland:awards/build/row_above with storage survisland:awards temp.R
execute unless data storage survisland:awards temp.award{layout:"above"} run function survisland:awards/build/row_side with storage survisland:awards temp.R
execute store result score @e[tag=survisland.awards.new] survisland.awards.row run data get storage survisland:awards temp.R.r
execute store result score @e[tag=survisland.awards.new] survisland.awards.pct run data get storage survisland:awards temp.R.pct
execute if data storage survisland:awards temp.R{win:1b} run tag @e[tag=survisland.awards.new] add survisland.awards.win
function survisland:awards/build/finish

