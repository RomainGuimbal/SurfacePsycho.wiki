# Usage
To non destructively edit SP objects : 
* Drag and drop modifiers from the asset library onto the object to edit
* Reorder them to your liking (top one is applied first)
* Set their parameters

# Modifiers order
* The mesher modifier should stay last (bottom) except for the following modifiers which must be after: 
   - Mirror
   - Curvature Analysis
   - Continuity Analysis
   - Any other viewer/analysis modifier

* Modifiers before the mesher act on the control geometry

For info about specific modifier see 

# Blender default modifiers you can use
Any deform modifier (which do not modify vertex indexing) works in part 1 of the stack (e.g. _Displace modifier_). It simply deforms the control geometry. 
You can also use an _Array modifier_ then a _Weld modifier_ on a _Bezier chain_

### Mirror modifier
As symmetry is important in product design, standard mirror modifier is supported on all entities.
However there are important things to note : 
* the mirror modifier(s) needs to be placed last
* Merge option can cause issues at export 
* Bisect and UV settings are not supported


# Individual Modifiers documentation
### For Bezier Patches
* [Bezier Patch Meshing](https://github.com/RomainGuimbal/SurfacePsycho/wiki/)
* [Connect Bezier Patch](https://github.com/RomainGuimbal/SurfacePsycho/wiki/Connect-Bezier-Patch-[Modifier])
* [Reorder Index](https://github.com/RomainGuimbal/SurfacePsycho/wiki/Reorder-Index-%5BTool-&-Modifier%5D)

...

### For Flat Patches
...

### For Curves
...

### Common
* Project on Flat Patch

...