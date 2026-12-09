
# Right click with the remote: next step, or back one while sneaking; every remote drives the same panel
execute if predicate {condition:"minecraft:entity_properties",entity:"this",predicate:{flags:{is_sneaking:true}}} run return run function survisland:awards/prev
function survisland:awards/next
