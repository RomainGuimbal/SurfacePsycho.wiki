* Split a mesh object by pressing `P`, [Reorder Index](https://github.com/RomainGuimbal/SurfacePsycho/wiki/Reorder-Index-%5BTool-&-Modifier%5D) tool might then be needed

* A convenient habit is to duplicate and apply one copy of a modifier (`Shift+D` then `Shift+A` can be very fast). This "synchronizes" the mesh in edit mode and is much clearer in many cases.

The use of GeometryNodes on meshes makes possible to benefit from many addons and vanilla blender tools : 
* [EdgeFlow addon](https://github.com/BenjaminSauder/EdgeFlow)
* LoopTools addon (Shipped with Blender)
* The sculpt mode and proportional editing
* (Work in progress : Collection instancing)

If you know some GeometryNodes, do not hesitate to modify and reuse the node groups to your liking. The GeometryNodes makes it relatively easy to understand some of the logic (by disabling and re enabling some groups and look at the result for example). The logic strongly relies on the indices of control geometries.