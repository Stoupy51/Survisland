
#> survisland:awards/fx/pct_text
#
# @executed	as @e[tag=survisland.awards.pct]
#
# @within	survisland:awards/fx/pct with storage survisland:awards temp.at
#
# @args		p (unknown)
#

# The empty root keeps the spacer line out of the bold style, so it stays 40 px wide
$data modify entity @s text set value ["",{text:"$(p) %",color:"white",bold:true},"\n","          "]

