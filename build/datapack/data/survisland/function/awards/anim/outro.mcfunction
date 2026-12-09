
#> survisland:awards/anim/outro
#
# @within	survisland:awards/anim/tick
#

# A cascade: the names slide back left and the percentages right as they fade, clear of the bars retracting between them,
# then the backdrop folds and the mannequins shrink away
execute if score #t survisland.awards.v matches 1 as @e[tag=survisland.awards.ui,type=block_display,tag=!survisland.awards.divider,tag=!survisland.awards.frame] run function survisland:awards/fx/retract
execute if score #t survisland.awards.v matches 1 as @e[tag=survisland.awards.name] run function survisland:awards/fx/fade {o:-128b,d:3,a:0,by:-350}
execute if score #t survisland.awards.v matches 1 as @e[tag=survisland.awards.pct] run function survisland:awards/fx/fade {o:-128b,d:3,a:0,by:350}
execute if score #t survisland.awards.v matches 4 as @e[tag=survisland.awards.name] run function survisland:awards/fx/fade {o:127b,d:0,a:0,by:0}
execute if score #t survisland.awards.v matches 4 as @e[tag=survisland.awards.pct] run function survisland:awards/fx/fade {o:127b,d:0,a:0,by:0}
execute if score #t survisland.awards.v matches 5 as @e[tag=survisland.awards.name] run function survisland:awards/fx/fade {o:4b,d:3,a:0,by:-150}
execute if score #t survisland.awards.v matches 5 as @e[tag=survisland.awards.pct] run function survisland:awards/fx/fade {o:4b,d:3,a:0,by:150}

execute if score #t survisland.awards.v matches 3 as @e[tag=survisland.awards.title] run function survisland:awards/fx/fade {o:-128b,d:3,a:1,by:150}
execute if score #t survisland.awards.v matches 3 as @e[tag=survisland.awards.desc] run function survisland:awards/fx/fade {o:-128b,d:3,a:1,by:150}
execute if score #t survisland.awards.v matches 6 as @e[tag=survisland.awards.title] run function survisland:awards/fx/fade {o:127b,d:0,a:1,by:0}
execute if score #t survisland.awards.v matches 6 as @e[tag=survisland.awards.desc] run function survisland:awards/fx/fade {o:127b,d:0,a:1,by:0}
execute if score #t survisland.awards.v matches 7 as @e[tag=survisland.awards.title] run function survisland:awards/fx/fade {o:4b,d:3,a:1,by:60}
execute if score #t survisland.awards.v matches 7 as @e[tag=survisland.awards.desc] run function survisland:awards/fx/fade {o:4b,d:3,a:1,by:60}
execute if score #t survisland.awards.v matches 3 as @e[tag=survisland.awards.divider] run function survisland:awards/fx/retract
execute if score #t survisland.awards.v matches 5 as @e[tag=survisland.awards.frame] run function survisland:awards/fx/retract
execute if score #t survisland.awards.v matches 9 as @e[tag=survisland.awards.backdrop] run data merge entity @s {transformation:{scale:[104f,0f,1f]},start_interpolation:0,interpolation_duration:6}

execute if score #t survisland.awards.v matches 1 as @e[tag=survisland.awards.mannequin] run attribute @s minecraft:scale base set 0.7
execute if score #t survisland.awards.v matches 2 as @e[tag=survisland.awards.mannequin] run attribute @s minecraft:scale base set 0.35
execute if score #t survisland.awards.v matches 3 at @e[tag=survisland.awards.mannequin] run particle minecraft:poof ~ ~0.4 ~ 0.25 0.3 0.25 0.02 20 force
execute if score #t survisland.awards.v matches 3 run kill @e[tag=survisland.awards.mannequin]
execute if score #t survisland.awards.v matches 16 run function survisland:awards/anim/outro_end

