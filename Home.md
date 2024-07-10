# Content
* [Setup](https://github.com/RomainGuimbal/SurfacePsycho/wiki/Setup)
* [Add surfaces and curves](https://github.com/RomainGuimbal/SurfacePsycho/wiki#add-surfaces-and-curves)
* [Modify and connect entities](https://github.com/RomainGuimbal/SurfacePsycho/wiki#modify-and-connect-them)
* [Export](https://github.com/RomainGuimbal/SurfacePsycho/wiki/Export)
* [Import](https://github.com/RomainGuimbal/SurfacePsycho/wiki/Import)
* [Tips for better workflow](https://github.com/RomainGuimbal/SurfacePsycho/wiki#tips-for-better-workflow)

# Workflow
* SurfacePsycho is made of : 
   * An asset library with **GeometryNodes modifiers** and STEP primitives (surfaces and curves)
   * A CAD file importer and exporter
   * Some buttons for efficiency

![screenshot surfacePsycho bcon LA 2024](https://github.com/RomainGuimbal/SurfacePsycho/assets/39882829/ff49cc10-80e7-42b6-a739-915056723e0f)

## Asset Library
To register it, make sure you clicked the add-on preference button

<img src="https://github.com/RomainGuimbal/SurfacePsycho/assets/39882829/0a982227-9129-4100-bc03-849f52b707a5" width="400">


SurfacePsycho asset library should appear in the `Asset Library` dropdown

<img src="https://github.com/RomainGuimbal/SurfacePsycho/assets/39882829/fd346539-6ec8-403c-8f0a-2c7d1f72c0d8" width="400">


## SP objects
* STEP primitives are just mesh objects with a mesher modifier (and some often used modifiers)
* The mesh serves as control geometry
* The mesher modifier provides the attributes required for the exporter to read and for interaction between objects
* Add them with `shift+A` (or drag and drop them from the library)
* New SP compatible objects can be made from scratch by adding the right modifiers to any mesh


# Modifiers
To non destructively edit SP objects : 
* Drag and drop modifiers from the asset library onto the object to edit
* Reorder them to your liking (top one is applied first)
* Change their parameters if needed

### Types
Modifiers are made for specific SP objects types. The current types are :
| Entity |   Icon & color | Entity |   Icon & color |
|---|---|---|---|
| Bi-cubic Bezier Patch  | ![Bicubic Primitive](https://github.com/RomainGuimbal/SurfacePsycho/assets/39882829/a9c76de6-a101-4602-83dd-448d9dd33f84)  | Flat Patch  | ![flat primitive](https://github.com/RomainGuimbal/SurfacePsycho/assets/39882829/a9921279-1aaf-49c6-9929-6a28a3beee5e)  |
| Any Order Patch | ![AOP primitive](https://github.com/RomainGuimbal/SurfacePsycho/assets/39882829/df4d0035-86cf-4cf3-bb7f-1f71f272c6e4) | Curves | ![Curve Primitive](https://github.com/RomainGuimbal/SurfacePsycho/assets/39882829/4cbfc44b-4549-4b42-be13-9b7c9bb7d6d8) |

_Note : Bi-cubic patches is a legacy from development (fixed topology was simpler to deal with for proof of concept)_

The colors and names helps you identify which modifier for which object type

## Modifiers order
* The mesher modifier should stay last (bottom), except if some mirror modifiers are added
* Modifiers before the mesher act on the control geometry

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

### For Flat Patches
* Copy Mesh Face
* Circle

### For Curves
* Blend Curve
* Continuities
* Raise or Lower Order
* Straight Curve On Surface
* Trim Range
* Circle

### Common
* Project on Flat Patch
* Sew and Symmetrize

## Blender default modifiers you can use
Any deform modifier (which do not modify vertex indexing) works in part 1 of the stack (e.g. _Displace modifier_). It simply deforms the control geometry. 
You can also use an _Array modifier_ then a _Weld modifier_ on a _Bezier chain_

In part 3 of the stack however, you can only use the following default modifiers if you want a proper step export :

### Mirror modifier
As symmetry is important in product design, standard mirror modifier is supported on all entities.
However there are important things to note : 
* the mirror modifier(s) needs to be placed last
* Merge option can cause issues at export 
* Bisect and UV settings are not supported

## Other Tools
* [Curvature Probes](https://github.com/RomainGuimbal/SurfacePsycho/wiki/Curvature-Probes)

## Smooth shading
Applying smooth shading works like on any mesh object. (Smooth shading is actually enabled if the first face of the control grid is shaded smooth)

## Compatibility
* SurfacePsycho models, can be open **without** the add-on ! They are perfectly standard .blend files. This is by design and is always the case
* Files made with older SP version might not export properly. For the moment, manual replacement with more recent version of modifiers is required


# Tips for better workflow

* Split a mesh object by pressing `P`, [Reorder Index](https://github.com/RomainGuimbal/SurfacePsycho/wiki/Reorder-Index-%5BTool-&-Modifier%5D) tool might then be needed

* A convenient habit is to duplicate and apply one copy of a modifier (`Shift+D` then `Shift+A` can be very fast). This "synchronizes" the mesh in edit mode and is much clearer in many cases.

The use of GeometryNodes on meshes makes possible to benefit from many addons and vanilla blender tools : 
* [EdgeFlow addon](https://github.com/BenjaminSauder/EdgeFlow)
* LoopTools addon (Shipped with Blender)
* The sculpt mode and proportional editing
* (Work in progress : Collection instancing)

If you know some GeometryNodes, also do not hesitate to modify the nodes to your liking. An important part of it is labeled and modular so it can be understood and reused. The logic strongly relies on the indices of control geometry.