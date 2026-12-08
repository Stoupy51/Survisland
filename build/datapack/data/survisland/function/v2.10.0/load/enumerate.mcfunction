
#> survisland:v2.10.0/load/enumerate
#
# @within	#survisland:enumerate
#

# If current major is too low, take this whole version, so an older version's minor and patch do not stay
execute unless score #survisland.major load.status matches 2.. run scoreboard players set #survisland.patch load.status 0
execute unless score #survisland.major load.status matches 2.. run scoreboard players set #survisland.minor load.status 10
execute unless score #survisland.major load.status matches 2.. run scoreboard players set #survisland.major load.status 2

# If current minor is too low, take this minor and its patch (only if major is correct)
execute if score #survisland.major load.status matches 2 unless score #survisland.minor load.status matches 10.. run scoreboard players set #survisland.patch load.status 0
execute if score #survisland.major load.status matches 2 unless score #survisland.minor load.status matches 10.. run scoreboard players set #survisland.minor load.status 10

# If current patch is too low, set it to the current patch (only if major and minor are correct)
execute if score #survisland.major load.status matches 2 if score #survisland.minor load.status matches 10 unless score #survisland.patch load.status matches 0.. run scoreboard players set #survisland.patch load.status 0

