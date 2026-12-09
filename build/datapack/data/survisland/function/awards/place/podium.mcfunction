
#> survisland:awards/place/podium
#
# @within	(public)
#

# Run where the winner's mannequin stands, looking where it must look
kill @e[type=marker,tag=survisland.awards.podium]
summon marker ~ ~ ~ {Tags:["survisland.awards.podium"]}
data modify entity @n[type=marker,tag=survisland.awards.podium] Rotation set from entity @s Rotation
data modify entity @n[type=marker,tag=survisland.awards.podium] Rotation[1] set value 0f
tellraw @s {text:"Podium du gagnant placé ici.",color:"green"}

