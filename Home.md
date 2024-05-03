# Concept
SurfacePsycho is based on a set of GeometryNodes modifiers and tools to use on specific mesh objects.
The geometry of those objects is then read by the addon exporter to produce `.STEP` files.

# Content
* [Setup](https://github.com/RomainGuimbal/SurfacePsycho/wiki/Setup)
* [Add surfaces and curves](https://github.com/RomainGuimbal/SurfacePsycho/wiki#add-surfaces-and-curves)
* [Modify and connect them](https://github.com/RomainGuimbal/SurfacePsycho/wiki#modify-and-connect-them)
* [Export](https://github.com/RomainGuimbal/SurfacePsycho/wiki/Export)
* [Tips for better workflow](https://github.com/RomainGuimbal/SurfacePsycho/wiki#tips-for-better-workflow)





# Add surfaces and curves
SurfacePsycho primitives are present in the `shift+A` menu as well as in the asset browser.

<img src="https://github.com/RomainGuimbal/SurfacePsycho/assets/39882829/6c87b0b5-bf57-49e1-b056-77dc0570447a" width="400">

## Supported entities
| Entity |   Icon & color |
|---|---|
| Bi-cubic Bezier Patch  | ![Bicubic Primitive](https://github.com/RomainGuimbal/SurfacePsycho/assets/39882829/a9c76de6-a101-4602-83dd-448d9dd33f84)  |
| Any Order Patch | ![AOP primitive](https://github.com/RomainGuimbal/SurfacePsycho/assets/39882829/df4d0035-86cf-4cf3-bb7f-1f71f272c6e4) |
| Flat Patch  | ![flat primitive](https://github.com/RomainGuimbal/SurfacePsycho/assets/39882829/a9921279-1aaf-49c6-9929-6a28a3beee5e)  |
| Any Order Bezier Segment |  ![AOC Primitive](https://github.com/RomainGuimbal/SurfacePsycho/assets/39882829/1f957c05-d63a-4070-b137-00af5f81a2f8) |
| Cubic Bezier Chain  | ![Chain Primitive](https://github.com/RomainGuimbal/SurfacePsycho/assets/39882829/58b8d1f0-a8c3-4b69-8afd-6a00f30aecc4)  |


_Note : You may find a "Bi-quadratic patch" in the add menu. It is in fact a bicubic patch controlled by a 3x3 grid. It cannot export as bi-quadratic. Same limitation when adding a linear sweep or straighten modifier._

_Note : The reason Bi-cubic patches have their own separated type is a legacy of development (as the algorithms are way simpler with fixed topology which allows quick proof of concepts). It is meant to be unified in the future._

## Rules on entities
* 1 Blender object = 1 SurfacePsycho entity
* New entity can be made from scratch by adding the right modifiers to any mesh.
* Meshes can be split by pressing `P`, [Reorder Index](https://github.com/RomainGuimbal/SurfacePsycho/wiki/Reorder-Index-%5BTool-&-Modifier%5D) tool might then be needed

# Modify and connect

## Modifiers order
The modifier stack is decomposed in 3 parts :
* 1 : Control-geometry deformers
* 2 : The mesher : converts the control-geometry to NURBS geometry, required for export
* 3 : Others (only mirror and combs for the moment)

<img src="https://github.com/RomainGuimbal/SurfacePsycho/assets/39882829/06ac9d77-25f0-427e-ba8b-578eb571fee2" width="400">

## Modifiers and Tools list
### For bi-cubic Patches
* Angle side
* Auto Midpoints Linear
* Auto Snap Continuities
* Connect to Bezier Segment
* Connect to Flat Patch
* Continuities
* Gradient Maps
* Mirror Control Points
* Quadratic to Cubic Control grid
* [Reorder Index](https://github.com/RomainGuimbal/SurfacePsycho/wiki/Reorder-Index-%5BTool-&-Modifier%5D)
* Straighten Rows
* Sweep
* Sweep Linear
* Trim 4 sides
* Reorder Index


### For Any Order Curves
* Blend Curve
* Continuities
* Raise or Lower Order
* Straight Curve On Surface
* Trim Range

### For Flat Patches
* Copy Mesh Face
* Circle

### For Bezier Chains
* Circle

### Common
* Project on Flat Patch
* Sew and Symmetrize

## Blender default modifiers you can use
Any deform modifier (which do not modify vertex indexing) works in part 1 of the stack (e.g. _Displace modifier_). It simply deforms the control geometry. 
You can also use an _Array modifier_ then a _Weld modifier_ on a _Bezier chain_

In part 3 of the stack however, you can only use the following default modifiers if you want a proper step export :

### Mirror modifier
As symmetry is important in product design, standard mirror modifier is well supported on all entities.
However there are important things to note : 
* the mirror modifier(s) needs to be placed in part 3 of the stack (see screenshot above) 
* Merge option can cause issues at export 
* Bisect and UV settings are not supported 

Apart from that, you can stack as may as you want with several axis enabled and make beautiful patterns 🤩 

## Other Tools
* Curvature Combs
* [Curvature Probes](https://github.com/RomainGuimbal/SurfacePsycho/wiki/Curvature-Probes)

## Smooth shading
Applying smooth shading works like on any mesh object. (Smooth shading is actually enabled if the first point of the control grid is shaded smooth)

# Tips for better workflow

* A very convenient habit is to duplicate and apply one copy of a modifier (`Shift+D` then `Shift+A` can be very fast). This "synchronizes" the mesh in edit mode and is much clearer in many cases.

The use of GeometryNodes on meshes makes possible to benefit from many addons and vanilla blender tools : 
* [EdgeFlow addon](https://github.com/BenjaminSauder/EdgeFlow)
* LoopTools addon (Shipped with Blender)
* The sculpt mode and proportional editing
* (Work in progress : Collection instancing)

If you know some GeometryNodes, also do not hesitate to modify the nodes to your liking. An important part of it is labeled and modular so can be understood and reused. The logic strongly relies on the indices of control geometry.