
#> survisland:awards/build/row_above
#
# @within	survisland:awards/build/row with storage survisland:awards temp.R
#
# @args		name (unknown)
#			x (unknown)
#			y (unknown)
#			color (unknown)
#

# A sentence sits above its bar: 9 blocks from x; the 72 spaces (9 blocks at scale 1.25) left-align it on the bar start
$data modify storage survisland:awards temp.R.text append value {text:"$(name)",color:"white"}
data modify storage survisland:awards temp.R.text append value "\n"
data modify storage survisland:awards temp.R.text append value "                                                                        "
$execute at @n[type=marker,tag=survisland.awards.anchor] rotated as @n[type=marker,tag=survisland.awards.anchor] positioned ^$(x) ^$(y) ^ run summon block_display ~ ~ ~ {Tags:["survisland.awards.ui","survisland.awards.new","survisland.awards.unfold","survisland.awards.rail"],block_state:{Name:"gray_concrete"},brightness:{sky:9,block:9},transformation:{translation:[-0.04f,-0.03f,-0.03f],left_rotation:[0f,0f,0f,1f],scale:[0f,0.42f,0.02f],right_rotation:[0f,0f,0f,1f]}}
$execute at @n[type=marker,tag=survisland.awards.anchor] rotated as @n[type=marker,tag=survisland.awards.anchor] positioned ^$(x) ^$(y) ^ run summon block_display ~ ~ ~ {Tags:["survisland.awards.ui","survisland.awards.new","survisland.awards.bar"],block_state:{Name:"$(color)"},brightness:{sky:15,block:15},transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[0f,0.36f,0.03f],right_rotation:[0f,0f,0f,1f]}}
$execute at @n[type=marker,tag=survisland.awards.anchor] rotated as @n[type=marker,tag=survisland.awards.anchor] positioned ^$(x) ^$(y) ^ run summon text_display ~ ~ ~ {Tags:["survisland.awards.ui","survisland.awards.new","survisland.awards.unfold","survisland.awards.name"],alignment:"left",background:0,shadow:1b,line_width:290,text:"",transformation:{translation:[3.9f,0.1f,0.04f],left_rotation:[0f,0f,0f,1f],scale:[1.25f,1.25f,1.25f],right_rotation:[0f,0f,0f,1f]},text_opacity:4b}
$execute at @n[type=marker,tag=survisland.awards.anchor] rotated as @n[type=marker,tag=survisland.awards.anchor] positioned ^$(x) ^$(y) ^ run summon text_display ~ ~ ~ {Tags:["survisland.awards.ui","survisland.awards.new","survisland.awards.pct"],alignment:"left",background:0,shadow:1b,text:["",{text:"0 %",bold:true},"\n","          "],transformation:{translation:[0.93f,-0.364f,0.04f],left_rotation:[0f,0f,0f,1f],scale:[1.5f,1.5f,1.5f],right_rotation:[0f,0f,0f,1f]},text_opacity:4b}
data modify entity @n[tag=survisland.awards.new,tag=survisland.awards.name] text set from storage survisland:awards temp.R.text
scoreboard players set @e[tag=survisland.awards.new,tag=survisland.awards.rail] survisland.awards.sy 9080
scoreboard players set @e[tag=survisland.awards.new,tag=survisland.awards.pct] survisland.awards.ofs 930
execute store result score @e[tag=survisland.awards.new,tag=!survisland.awards.rail,tag=!survisland.awards.name] survisland.awards.wmax run data get storage survisland:awards temp.R.share 9000

