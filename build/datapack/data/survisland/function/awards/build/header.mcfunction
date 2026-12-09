
#> survisland:awards/build/header
#
# @executed	as the player & at current position
#
# @within	survisland:awards/show with storage survisland:awards temp.L
#
# @args		title (string)
#			desc (string)
#			bsy (unknown)
#			ytitle (unknown)
#			ydiv (unknown)
#			ydesc (unknown)
#			ytop (unknown)
#

# Backdrop, title, gold divider and description, hidden until the title animation opens them
# The backdrop is a space's background: 5 px wide starting 2 px left of the entity, 10 px tall, at 0.025 block per px
execute at @n[type=marker,tag=survisland.awards.anchor] rotated as @n[type=marker,tag=survisland.awards.anchor] positioned ^ ^0.15 ^-0.06 run summon text_display ~ ~ ~ {Tags:["survisland.awards.ui","survisland.awards.new","survisland.awards.backdrop"],text:" ",background:-401600496,transformation:{translation:[-1.4f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[104f,0f,1f],right_rotation:[0f,0f,0f,1f]}}
$scoreboard players set @e[tag=survisland.awards.new,tag=survisland.awards.backdrop] survisland.awards.sy $(bsy)
$execute at @n[type=marker,tag=survisland.awards.anchor] rotated as @n[type=marker,tag=survisland.awards.anchor] positioned ^ ^$(ytitle) ^0.02 run summon text_display ~ ~ ~ {Tags:["survisland.awards.ui","survisland.awards.new","survisland.awards.title"],text:{text:"$(title)",color:"#FFD24A",bold:true},background:0,shadow:1b,line_width:400,transformation:{translation:[0f,0.12f,0f],left_rotation:[0f,0f,0f,1f],scale:[2.6f,2.6f,2.6f],right_rotation:[0f,0f,0f,1f]},text_opacity:4b}
$execute at @n[type=marker,tag=survisland.awards.anchor] rotated as @n[type=marker,tag=survisland.awards.anchor] positioned ^ ^$(ydiv) ^0.01 run summon block_display ~ ~ ~ {Tags:["survisland.awards.ui","survisland.awards.new","survisland.awards.divider"],block_state:{Name:"yellow_concrete"},brightness:{sky:15,block:15},transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[0f,0.03f,0.01f],right_rotation:[0f,0f,0f,1f]}}
$execute at @n[type=marker,tag=survisland.awards.anchor] rotated as @n[type=marker,tag=survisland.awards.anchor] positioned ^ ^$(ydesc) ^0.02 run summon text_display ~ ~ ~ {Tags:["survisland.awards.ui","survisland.awards.new","survisland.awards.desc"],text:{text:"$(desc)",color:"#C9CDD6"},background:0,shadow:1b,line_width:360,transformation:{translation:[0f,-0.08f,0f],left_rotation:[0f,0f,0f,1f],scale:[1f,1f,1f],right_rotation:[0f,0f,0f,1f]},text_opacity:4b}
execute at @n[type=marker,tag=survisland.awards.anchor] rotated as @n[type=marker,tag=survisland.awards.anchor] positioned ^ ^0.15 ^-0.04 run summon block_display ~ ~ ~ {Tags:["survisland.awards.ui","survisland.awards.new","survisland.awards.frame"],block_state:{Name:"yellow_concrete"},brightness:{sky:15,block:15},transformation:{translation:[-0.1f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[0f,0.025f,0.01f],right_rotation:[0f,0f,0f,1f]}}
$execute at @n[type=marker,tag=survisland.awards.anchor] rotated as @n[type=marker,tag=survisland.awards.anchor] positioned ^ ^$(ytop) ^-0.04 run summon block_display ~ ~ ~ {Tags:["survisland.awards.ui","survisland.awards.new","survisland.awards.frame"],block_state:{Name:"yellow_concrete"},brightness:{sky:15,block:15},transformation:{translation:[-0.1f,-0.025f,0f],left_rotation:[0f,0f,0f,1f],scale:[0f,0.025f,0.01f],right_rotation:[0f,0f,0f,1f]}}
function survisland:awards/build/finish

