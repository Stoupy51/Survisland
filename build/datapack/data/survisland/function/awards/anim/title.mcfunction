
#> survisland:awards/anim/title
#
# @within	survisland:awards/anim/tick
#

# The backdrop and the frame open, the title drops in while it fades in, the divider grows from the middle, then the description rises in
execute if score #t survisland.awards.v matches 1 as @e[tag=survisland.awards.backdrop] run function survisland:awards/fx/unfold {a:1,d:8}
execute if score #t survisland.awards.v matches 1 as @e[tag=survisland.awards.frame] run data merge entity @s {start_interpolation:0,interpolation_duration:10,transformation:{translation:[-6.6f,0f,0f],scale:[13f,0.025f,0.01f]}}
execute if score #t survisland.awards.v matches 8 as @e[tag=survisland.awards.title] run function survisland:awards/fx/fade {o:127b,d:3,a:1,by:-84}
execute if score #t survisland.awards.v matches 11 as @e[tag=survisland.awards.title] run function survisland:awards/fx/fade {o:-128b,d:0,a:1,by:0}
execute if score #t survisland.awards.v matches 12 as @e[tag=survisland.awards.title] run function survisland:awards/fx/fade {o:-1b,d:5,a:1,by:-36}
execute if score #t survisland.awards.v matches 10 as @e[tag=survisland.awards.divider] run data merge entity @s {start_interpolation:0,interpolation_duration:12,transformation:{translation:[-3.5f,0f,0f],scale:[7f,0.03f,0.01f]}}
execute if score #t survisland.awards.v matches 13 as @e[tag=survisland.awards.desc] run function survisland:awards/fx/fade {o:127b,d:3,a:1,by:56}
execute if score #t survisland.awards.v matches 16 as @e[tag=survisland.awards.desc] run function survisland:awards/fx/fade {o:-128b,d:0,a:1,by:0}
execute if score #t survisland.awards.v matches 17 as @e[tag=survisland.awards.desc] run function survisland:awards/fx/fade {o:-1b,d:5,a:1,by:24}
execute if score #t survisland.awards.v matches 24.. run scoreboard players set #anim survisland.awards.v 0

