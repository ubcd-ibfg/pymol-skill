# Simple Rotation Movie: 360° turntable
# ========================================
# Run: @movie-rotation.pml
#
# Creates a 360-frame rotation movie around the Y axis.
# Frames are saved as PNGs — assemble with ffmpeg:
#   ffmpeg -framerate 30 -i frames/frame_%04d.png -c:v libx264 -pix_fmt yuv420p movie.mp4

fetch 1UBQ, async=0
remove solvent

# Set up appearance
show_as cartoon
spectrum count, rainbow, polymer.protein
bg_color white
set ray_opaque_background, 1

# Orient and define movie
orient
mset 1 x360

# Create rolling rotation
util.mroll 1, 360, 1

# Uncomment to ray trace each frame (slow but high quality):
# set ray_trace_frames, 1

# Export frames
mpng frames/frame_
