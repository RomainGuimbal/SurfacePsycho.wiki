# SurfacePsycho Blender addon



## Exporting
SurfacePsycho exports its geometric entities as **.STEP** files. 

Note : If you are not familiar with mechanical or product design industry and wonder what is this format, you probably don't need it. All other Blender exporting formats can export SurfacePsycho entities as standard meshes.

Supported entities are :
* Bi-cubic bezier patches
* Flat patches
* Bezier segments of any order

*Note that each Blender object only contains one of those. Each patch/segment has its object.*

### Export button
N pannel > Edit > SurfacePsycho > Quick export

This creates a file in the folder of the blend file. If the blend file never been saved, it exports in the temp folder (the default path for renders). 

##
