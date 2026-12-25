# What improved the sample icons

Open the bundled example SVGs alongside their preview. These decisions are examples of how to diagnose a draft, even when your game's style is different.

| Subject | Problem at small size | Drawing change |
| --- | --- | --- |
| Ember Core | Nested borders made it read as a fire badge | A flame crossing the rim, three projecting clamps, and yellow light along the inner ledge made it read as a physical core |
| Neon Beetle | Thin legs disappeared and the split shell looked like a shield | Broad hooked front pincers, angled feet, and a bright visor gave it a recognizable head and limbs |
| Void Battery | Several bright stripes competed with the bolt, and the cap looked detached | A broad lid plane, white bolt, thicker terminal neck, and an orbit that crosses in front at the bottom established a clear order |

For review, name the first thing you see at the smallest size. If it is a detached sparkle or strip of trim, reduce it and make the key feature larger. Check the silhouette in grayscale if it reads only through color. Reduce fine detail on small exports if it merges into noise. Use large highlights and colored shadows to separate surfaces without relying on a gradient everywhere.

## Geometry and shine

Start with the flat silhouette and check that repeated parts have consistent spacing and thickness. For a gear, rotate one tooth profile around the hub and give the tooth roots room to read. For other subjects, use the same idea for matching feet, vents, teeth, or tabs. Run the same check on any openings that are meant to repeat.

Choose a dominant light direction. Place a broad highlight along the lit bevel, then carry the same light onto the nearby faces. Use a darker, warmer or cooler plane on the far side to show thickness. Save the brightest accent for the reflective surface you want the eye to land on. At the smallest display size, check that the shape still reads with the shine removed and that the shine does not fill gaps needed to recognize the silhouette.

When redrawing an existing icon, compare the visible footprint at the same display size. Two identical canvases can hold very different amounts of artwork. If the new icon reads smaller, adjust its scale and optical center before adding details, while keeping enough transparent padding for the outline.

If a signature feature looks the wrong size after a redraw, align both canvases and measure the visible feature in the reference. Compare the actual filled shape, the thickness of its outline, and where it joins the body before adjusting its proportions by eye.

Where a fin, leg, handle, or similar part attaches to the body, extend its root under the body layer. Avoid making the join with two outlines that barely touch. Check the joint on both the full-size artwork and the smallest render.

## Character portraits

Decide which expression should read before drawing accessories. Match the brow angle, eye shape, and mouth to that expression. At the smallest size, hide the names and check whether the faces still convey different emotions. Keep cheek marks and reflections clear of the eyes, mouth, and muzzle boundary. For paired eyes, put catchlights on the same side of both pupils.

For creature portraits, choose the view that exposes the most recognizable feature. A profile can show a hooked beak and swept feathers, while a frontal view can frame paired horns or a heavy brow. At full size, trace the visible edge of each overlapping feature. Keep cheek and throat highlights inside their own contours and leave the eye rims clear.

## Rarity sets

Keep the family shape and a shared anchor, such as the lower tip of a shield. Give each tier a distinct contour. Compare solid silhouettes at the smallest display size, without color, emblems, or labels. If a tier disappears into the base shape, expose more of its defining feature while keeping its roots attached. Check the colored set again for crowded edges.

## Vehicles and machinery

Trace the function of each prominent part. For example, follow a propeller through its hub and shaft into the hull. Remove decorative panels or vents that obscure how a mechanism works.

Build the chassis, then place wheels on a common ground line before rotating the vehicle as a unit. Put moving parts on visible pivots. At the smallest size, check both connections and intentional gaps. A bucket touching a track or a propeller merging into the hull can pass a connectivity check while making the mechanism hard to read.

## Buildings

Align walls, roof ridges, and supports before placing windows and trim. Carry matching roof slopes across paired towers. Check openings against the eaves and foundation at the smallest size, and keep stripes inside tapered walls. A building's silhouette should identify its purpose even when the door and window details disappear.

## Isometric icons

Lay out shared corners once. Draw each face and its details in the same local coordinates, then project them together so circles become ellipses and parallel trim follows the edges. Draw shared seams once. Keep small details clear of the bevels and compare the light, middle, and dark faces at HUD size.

## Elemental effects

Give each spell a distinct silhouette at 48 px. Sweep flame tails away from a solid hot core, fan ice facets from a common impact point, and keep the bends of a lightning bolt open. Hide secondary arcs, sparks and glow for a second render. Keep an effect only if it clarifies direction or impact without breaking the outline into stray pieces. Confine the brightest highlights to the core or the lit face.

## Material passes

For natural forms, vary the curves while keeping a consistent light direction. Draw stems behind the shapes they support. In a cluster, give the front object a continuous edge and hide the rear outlines beneath it. At HUD size, look for stray slivers of color at stem joints, leaf tips, and the edges of overlapping fruit.

Keep a copy of the approved shape. Change one material at a time and compare the result beside the original. Use the lighting and contrast already present in the set.

| Surface | How to place the reflection | What to check at HUD size |
| --- | --- | --- |
| Gold | Move from pale butter yellow on lit edges through saturated yellow to amber in shadow. Follow the curve of a rim and light only the tooth faces that point toward the source. | The tooth gaps and center still read. A bright ring around the whole object can flatten it. |
| Polished steel | Put a hard white band next to a cool blue-gray plane. Repeat its angle across parallel surfaces, keeping the outer contour intact. | Paired parts still look equally sized. If the band reads as a cut, soften the value change or widen the midtone. |
| Curved glass | Place one bright reflection on the lit side and a softer crescent opposite it. Keep some saturated glass visible between them. | The lens stays colored and its rim stays continuous. Drop the crescent if the reflections merge. |
| Cut gems | Build adjacent facets from shared vertices. Give each face its own value, then inset a reflection inside the lit face. | The cut is legible before adding shine. Shorten a reflection that joins separate faces into one stripe. |
| Liquid in glass | For a resting liquid, keep its surface level even when the bottle tilts. Inset the liquid from the outer wall. Give the opening, stopper, and glass separate lighting shapes. | Check the gap between the shoulder reflection and the liquid line. Remove a neck shadow if it covers the seam under the stopper. |
| Recessed dial | Use one center for the rim, face, markings, and pivot. Put the brightest arc on the raised lip and a narrow shadow just inside it. Offset the needle shadow toward the opposite side of the dial. | Check that the needle clears the markings and the shadow reads as depth without creating a second pointer. |

Show the same crop and display size for both versions. If the material effect hides the object's main feature, simplify the reflection before changing geometry.

Match the shape of the reflection to the surface. Use a straight band across flat metal, a tapered arc along a curved rim, and a foreshortened oval on a convex lens. Keep paired surfaces under the same light. Apply the reflection through the surface fill or an inset mask, leaving the outline and joins visible. Compare the exported pixels outside the intended area with the approved base. An alpha match alone can miss paint spilling across an opaque outline. If the renderer blends an edge differently, preserve the original protected pixels in the final export and disclose any export-only correction.
