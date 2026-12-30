# Fusion page recipes (compositing, motion graphics, VFX)

Keys are macOS (on Windows Command becomes Ctrl and Option becomes Alt). Pages: `rm` Reference
Manual (Fusion Fundamentals at rm p1318-1967 and the node reference at rm p1970-3082), `bg`
Beginner's Guide Lesson 9 (bg p524-566), `vfx` Visual Effects Guide, `avfx` Advanced VFX Guide.
The node catalog is in [effects.md](effects.md#fusion-nodes),
and Fusion keys are in [shortcuts.md](shortcuts.md#fusion-page).

## Mental model to teach first

- Fusion works on **one clip at a time** (a "composition"). Open the Fusion page with the
  playhead over a clip, and you'll see **MediaIn1 → MediaOut1**. Everything you add goes between
  them. The result shows up in the Edit timeline in place of the clip.
- **Nodes, not layers.** Images flow along the lines. Each node does one thing. Inputs are
  color-coded triangles: on a **Merge**, **yellow is the background** and **green is the foreground**.
  The blue input is a mask (vfx p51, p79).
- **Two viewers:** select a node and press **1** or **2** to view it in the left or right viewer
  (vfx p39). Show the result on one and the node you're working on on the other.
- **Inspector** (top right) shows the selected node's parameters. **Keyframes** and **Spline**
  editors (top toolbar) handle timing (vfx p178-181).
- **Shift-Space** opens Select Tool to add any node by name. With a node selected, the new
  node is inserted after it.

## 1. Get a clip into Fusion

- **One clip:** park the playhead on it in Edit and click the Fusion page (Shift-5).
- **Several clips as one composite:** select them in the timeline > right-click > **New Fusion
  Clip** (rm p1374).
- **Blank canvas (motion graphics):** Effects Library > Toolbox > Effects > drag **Fusion
  Composition** onto the timeline (rm p1378). You can also right-click in a bin > New Fusion
  Composition.
- **Extra media:** drag clips from the Media Pool into the Node Editor to make new MediaIn nodes
  (vfx p87).

## 2. Put one image over another (Merge)

1. Drag the output of the foreground node onto the output of the background node. Fusion
   adds a **Merge** automatically, with the foreground as green and the background as yellow
   (vfx p87).
2. Inspector > Merge: **Center, Size, Angle** position the foreground. **Blend** sets opacity
   and **Apply Mode** sets blend modes (Screen, Multiply...).
3. **Background** node (Generator) makes a solid color or gradient.

## 3. Animate something (keyframes)

1. Go to the first frame and click the **keyframe button** (gray diamond) beside a parameter in the
   Inspector. It turns red.
2. Move to a later frame and change the value; a keyframe is added automatically
   (bg p545-546).
3. Shape the motion in the **Spline** editor: select keyframes and use its toolbar buttons (Smooth,
   Linear, Step...) to ease them. Shift the timing in the **Keyframes** editor (vfx p178-181,
   rm p1565-1610).
4. **Modifiers** animate without keyframes: right-click a parameter > Modify With > Shake,
   Perturb, Expression, Tracker... (rm p3043-3083, vfx p100).
5. Lessons: vfx p190-212 (addendum), avfx.

## 4. Titles and motion graphics

- **Text+** node (Generator): type text in the Inspector. Tabs: Text, Layout, Transform,
  Shading. Use Write On for type-on effects (bg p545). One Text+ node can hold several lines (vfx
  p160-189, rm p2431).
- Shapes: **sRectangle, sEllipse, sText... → sRender** for crisp vector graphics (rm p2777-2817).
- Masks for reveals: add a **Rectangle** or **Ellipse** mask into a node's blue input and
  animate it (rm p2511-2546).
- **Save as a template:** select the nodes > right-click > **Macro > Create Macro**, choose the
  controls to show, then save. A macro saved to the `Fusion/Templates/Edit/Titles` folder appears in
  the Edit page's Effects Library > Titles (vfx p185-186, rm p1483). Folders:
  - macOS: `~/Library/Application Support/Blackmagic Design/DaVinci Resolve/Fusion/Templates/Edit/Titles`
  - Windows: `C:\Users\<you>\AppData\Roaming\Blackmagic Design\DaVinci Resolve\Support\Fusion\Templates\Edit\Titles`
  - Linux: `~/.local/share/DaVinciResolve/Fusion/Templates/Edit/Titles`

## 5. Track something and stick an element to it

- **Tracker** (point tracking): add a Tracker node, place the tracker box on a high-contrast
  detail, then track forward. Connect a foreground to it and set Operation to Match Move
  (rm p1830-1843), or right-click a Merge's Center > Modify With > Tracker Position (vfx p75,
  p100, rm p2889).
- **Planar Tracker** (flat surfaces like screens and signs): draw a shape around the surface,
  track it, then create a **Planar Transform** for the replacement image. Once that exists you
  can delete the Planar Tracker (vfx p108-130, rm p2870).
- **Camera Tracker** (3D scenes) is in avfx p148-178 and rm p2854.
- Simple tracking without Fusion: the Color page Tracker, or Resolve FX Picture in Picture and a
  tracked window.

## 6. Green screen

1. MediaIn (green screen) → **Delta Keyer** → Merge (as foreground) over the background plate.
2. Delta Keyer: pick the screen color with the eyedropper, then refine the matte (Threshold,
   Clean Foreground, Clean Background) while viewing the alpha: click the viewer and press **A**
   (rm p1515). Add a **Clean Plate** node first for uneven screens (vfx p132-158, p140, rm p2565).
3. Garbage-matte the edges: draw a **Polygon** mask and connect it to the keyer, choosing
   Garbage Matte as the input (vfx p143).
4. Easier but less control: Resolve FX 3D Keyer on the Edit page (rm p3642).

## 7. Classic VFX lessons (follow the book)

| Task | Lesson |
|---|---|
| Split screen, clone yourself | vfx p52-78 |
| Replace a sky | vfx p80-106; also the Color page Sky Replacement FX (cg p118-133) |
| Replace a sign or phone screen | vfx p108-130 |
| Green screen | vfx p132-158; avfx p60-102 |
| Animated titles | vfx p160-188 |
| 3D scenes and cameras | avfx p20-58 |
| Rain, particles | avfx p104-146 (pEmitter → pRender) |
| 3D camera tracking | avfx p148-178 |
| USD workflows | avfx p180-218 |

## 8. Performance tips

- Lower the playback load: proxy media and Timeline Proxy Resolution (Playback menu), and the
  viewer's proxy handling (rm p206-219).
- Render cache for Fusion: right-click the clip in the Edit timeline > **Render Cache Fusion
  Output** (rm p206-211).
- Fusion effects are slow on long clips. Keep compositions short, and set the comp range to the
  clip.
