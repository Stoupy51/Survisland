
# Frame 1 comes 3 ticks later: an interpolation only plays on an entity the client already tracks, and 1 tick is too short for it.
# Counting from -2 keeps the wait when this runs inside a frame, whose own reschedule of 1t replaces any other.
scoreboard players set #t survisland.awards.v -2
schedule function survisland:awards/anim/frame 1t replace
