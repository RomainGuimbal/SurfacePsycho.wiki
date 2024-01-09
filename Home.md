# SurfacePsycho Blender addon Documentation

## Concept
The addon is based on a set of GeometryNodes modifiers and tools to use on specific mesh objects.
If properly used, the geometry of those objects is then read by the addon exporter to produce .Step files. Those files can then be imported in any CAD software!

## Setup
Install it like any addon and click "Add assets path" to add the addon assets as a new asset library.

![Capture d’écran 2023-11-10 1914491](https://github.com/RomainGuimbal/SurfacePsycho/assets/39882829/6feab73f-c3b1-4c2e-9eeb-09e8047a659f)

You should find a new Asset library in your asset browser

![Capture d’écran 2024-01-09 180442](https://github.com/RomainGuimbal/SurfacePsycho/assets/39882829/d2bd4853-f1f2-4459-a729-aa50d667aa21)


## Add surfaces and curves
SurfacePsycho custom primitives are present in the `shift+A` menu as well as in the asset browser.

![Capture d’écran 2023-11-10 191141](https://github.com/RomainGuimbal/SurfacePsycho/assets/39882829/6c87b0b5-bf57-49e1-b056-77dc0570447a)

Supported entities are :
* Bi-cubic bezier patches
* Flat patches
* Bezier segments of any order
*Note that each Blender object only contains one entity. Each patch/segment has its object.*

Bi-quadratic patch primitive is in fact a bicubic patch controlled by a simpler grid. It cannot export as bi-quadratic. Same limitation when adding a linear sweep or straighten modifier.

## Modify and connect

### Modifiers order
The modifier stack is decomposed in 3 parts :
*1 : The control grid deformers
*2 : The Patch meshing (converts the grid to the patch)
*3 : Others (mirror and combs for the moment)

![Capture d’écran 2023-11-11 164556](https://github.com/RomainGuimbal/SurfacePsycho/assets/39882829/06ac9d77-25f0-427e-ba8b-578eb571fee2)

### Mirror modifier
As symmetry is important in product design, mirror modifier is well supported by SurfacePsycho entities.
However there are important things to note : 
* the mirror modifier(s) needs to be in part 3 of the modifier stack (see screenshot above) 
* Merge option can cause issues at export 
* Bisect and UV settings are not supported 

Apart from that, you can stack as may as you want with several axis enabled and make beautiful patterns 🤩 

## Export
SurfacePsycho exports its geometric entities as **.STEP** files. 

Note : If you are not familiar with mechanical or product design industry and wonder what is this format, you probably don't need it. All other Blender exporting formats can export SurfacePsycho entities as standard meshes.

Blender standard bezier curves can't be exported. (A converter is planned for a future release)

### Export button
`N panel > Edit > SurfacePsycho > Quick export`
Quick export creates a file in the same folder as your blend file. If the blend file never been saved, it exports in the temp folder (the default path for renders).

## Tips for better workflow
The use of GeometryNodes on meshes makes possible to benefit from many addons and vanilla blender tools : 
* [EdgeFlow addon](https://github.com/BenjaminSauder/EdgeFlow)
* LoopTools addon (Shipped with Blender)
* The sculpt mode and proportional editing
* (Work in progress : Collection instancing) 
*Deforming modifiers

If you know some GeometryNodes, also do rot hesitate to modify the nodes to your liking. An important part of it is labeled and modular so can be understood and reused. The logic strongly relies on the indices of control geometry.