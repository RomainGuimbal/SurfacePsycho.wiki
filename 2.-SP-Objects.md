# Usage
Add SP objects with `shift+A` or from the asset library

# What makes an object SP compatible ?
* SP objects are just mesh objects with a mesher modifier
* The mesh serves as control geometry
* The mesher modifier provides the attributes required for the exporter to read and for interaction between objects
* New SP compatible objects can be made from scratch by adding the right modifiers to any mesh


# Types
| Entity |   Icon & color | Entity |   Icon & color |
|---|---|---|---|
| NURBS Patch  | ![Bicubic Primitive](https://github.com/RomainGuimbal/SurfacePsycho/assets/39882829/a9c76de6-a101-4602-83dd-448d9dd33f84)  | Flat Patch  | ![flat primitive](https://github.com/RomainGuimbal/SurfacePsycho/assets/39882829/a9921279-1aaf-49c6-9929-6a28a3beee5e)  |
| Bezier Patch | ![AOP primitive](https://github.com/RomainGuimbal/SurfacePsycho/assets/39882829/df4d0035-86cf-4cf3-bb7f-1f71f272c6e4) | Curves | ![Curve Primitive](https://github.com/RomainGuimbal/SurfacePsycho/assets/39882829/4cbfc44b-4549-4b42-be13-9b7c9bb7d6d8) |


# Curves
They are made of a single "_wire_", a loop (open or closed) of several _segments_.

Segments are also what makes the sides of patches