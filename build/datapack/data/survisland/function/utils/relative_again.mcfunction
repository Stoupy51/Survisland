
#> survisland:utils/relative_again
#
# @executed	as @a & at @s
#
# @within	survisland:utils/coord_stick_swap {run:"function survisland:utils/relative_again",with:{}}
#

# Keep the first position, if there is one
execute if score @s survisland.relative.x matches -2147483648.. run tag @s add survisland.relative
function survisland:utils/relative

