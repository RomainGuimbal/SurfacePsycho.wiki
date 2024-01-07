# SurfacePsycho Blender addon Documentation

## Concept
The addon is based on a set of GeometryNodes modifiers and tools to use on specific mesh objets.
If properly used, the geometry of thoses objects can then be read by by the addon to expprt as .Step files. Thoses files can then be imported in any CAD software! 

## Add surfaces and curves
Supported entities are :
* Bi-cubic bezier patches
* Flat patches
* Bezier segments of any order


## Modify and connect

### Mirror modifier
As symetry is important in product design, mirror modifier is well supported by SurfacePsycho entities.
However there are important things to note : 
* the mirror modifier(s) needs to be in part 3 of the modifier stack (see screenshot) 
* Merge option can cause issues at export 
* Bissect and UV settings are not supported 

Appart from that, you can stack as may as you want with several axis enabled and make beautiful patterns 🤩 

## Export
SurfacePsycho exports its geometric entities as **.STEP** files. 

Note : If you are not familiar with mechanical or product design industry and wonder what is this format, you probably don't need it. All other Blender exporting formats can export SurfacePsycho entities as standard meshes.

Blender standard bezier curves can't be exported. (A converter is planned for a future release)

*Note that each Blender object only contains one of those. Each patch/segment has its object.*

### Export button
N pannel > Edit > SurfacePsycho > Quick export

This creates a file in the folder of the blend file. If the blend file never been saved, it exports in the temp folder (the default path for renders). 

## Tips for better workflow
The use of GeometryNodes on meshes makes possible to benefit from many addons and vanilla blender tools : 
* [EdgeFlow addon](https://github.com/BenjaminSauder/EdgeFlow)
* LoopTools addon (Shipped with Blender)
* The sculpt mode and proportional editing
* (Work in progress : Collection instancing) 
*Deforming modifiers

If you know some GeometryNodes, also do rot hesitate to modify the nodes to your liking. An important part of it is labeled and modular so can be understood and reused. The logic strongly relies on the indices of control geometry.


Enjoy and share your work !