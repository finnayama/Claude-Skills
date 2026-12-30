# Color page recipes

Keys are macOS (on Windows Command becomes Ctrl and Option becomes Alt). Pages: `rm`
Reference Manual, `bg` Beginner's Guide (color is Lessons 4-6, bg p214-358), `cg` Colorist
Guide. Color page shortcuts are in [shortcuts.md](shortcuts.md#color-page).

## Mental model to teach first

- **Each clip has its own grade**, built from **nodes** in the Node Editor (top right). A node is
  one adjustment layer, and image data flows left to right. Most palette controls along the
  bottom (Primaries, Curves, Qualifier, Window, Tracker, Magic Mask, Blur, Key, Sizing) edit the
  **selected node**.
- **Order of work:** color management, then balance (exposure, contrast, white balance), then
  match shots, then secondaries (skin, sky, windows), then the look, then noise and
  sharpening last. One job per node, labelled (right-click > Node Label). The orange outline marks
  the selected node.
- **Trust the scopes, not your eyes.** The Scopes palette (lower right) shows Waveform, Parade,
  Vectorscope, Histogram and CIE (rm p3115-3158). Parade reads white balance: the R, G and B
  tops should line up on something white. On the vectorscope, the skin-tone indicator line is
  where faces should fall.
- **Free vs Studio here:** Magic Mask, noise reduction (Motion Effects palette), Film Look
  Creator, Face Refinement and most AI FX are Studio. See [effects.md](effects.md#studio-only).

## 1. Color management (do this once per project)

1. Shift-9 Project Settings > **Color Management** > Color science **DaVinci YRGB Color
   Managed** (bg p245, rm p153).
2. Leave **Automatic color management** on and choose the **SDR** or **HDR** processing preset.
   HDR is the better choice for mixed log and normal footage, even for SDR delivery. Output
   color space stays **Rec.709 Gamma 2.4** for most web and TV work (bg p245-246).
3. Tagged clips (RAW, many MOV and MXF files) convert automatically. For untagged log clips
   (drones, GoPro, phones), right-click the clip thumbnail > **Input Color Space** and pick the
   camera's profile, for example DJI > D-Log (bg p247-248).
4. Prefer per-node control? Leave color science on YRGB and add a **Color Space Transform**
   Resolve FX on the first node instead (rm p3613).
5. Lessons: bg p240-248, cg p29-69.

## 2. Primary correction (balance)

1. Select the clip on the Color page timeline. Its first node is selected by default.
2. **Primaries palette > Color Wheels** (rm p3202): Lift (shadows), Gamma (midtones), Gain
   (highlights), and Offset (everything). The ring under each wheel sets brightness; dragging the
   wheel's center sets color.
   - Contrast: watch the waveform. Lower Lift until the darkest parts sit just above the bottom
     without piling up, and raise Gain until the brightest parts are near, not past, the top.
   - White balance: with the **White Balance eyedropper** (bottom-left of the Primaries palette,
     rm p3181) click something that should be neutral, or push the wheels until the Parade aligns.
3. Palette rows: **Temp, Tint, Contrast, Pivot, Color Boost, Shadows, Highlights, Saturation, Hue,
   Lum Mix** (rm p3200-3201).
4. **A** (Auto, lower left of Primaries) or **Option-Shift-C** gives a neutral starting point
   (rm p3183).
5. **Log Wheels** mode (Shadow/Midtone/Highlight) gives narrower, film-style ranges. **HDR
   palette** zones give fine exposure control (rm p3206, p3214). Both work on SDR too.
6. Compare: **Option-D** bypasses the current clip's grade; **Shift-D** bypasses all grades
   (bg p237). To compare with a still, select it in the Gallery and press **Command-W** to toggle the
   wipe; Option-W inverts it (cg p83-88, rm p3392).
7. Lessons: bg p214-270, cg p29-69.

## 3. Curves (rm p3244)

- **Custom** curves: an S-curve adds contrast. Unlink YRGB to edit one channel.
- **Hue vs Hue / Hue vs Sat / Hue vs Lum:** click one of the six color patches under the curve to
  add points around that hue, or click on the image in the viewer, then drag the middle point (rm p3260). Typical uses: push grass toward teal, desaturate a loud
  shirt, darken a blue sky.
- **Lum vs Sat:** desaturate deep shadows or highlights (cleaner blacks). **Sat vs Sat** softens
  over-saturated colors.
- Right-click a point to delete it (bg p259).

## 4. Fix one area (secondaries)

Add a new serial node (**Option-S**) first, so the fix stays separate.

- **Qualifier** (eyedropper icon palette, rm p3294): choose HSL, then drag over skin or sky in the
  viewer. **Shift-H** shows the matte in the viewer (bg p302). Tidy it with the Matte Finesse
  controls, such as Clean Black, Clean White and Blur Radius. Then grade only that area. Typical uses: skin, sky,
  removing a color cast in one area.
- **Power Windows** (rm p3322): circle, linear, polygon, curve and gradient. Drag a circle onto a
  face and soften it; invert it for a vignette. Combine with a qualifier for "skin, but only on
  this face".
- **Tracker** (rm p3366): with the window on the node, open Tracker > Window > press **Track
  forward**. Use Command-T to track forward and Option-T to track backward, then check the
  ends. For a moving person, **Magic Mask** (Studio) can paint a person or object and track it
  (rm p3338-3365).
- **Color Warper** (rm p3272): drag colors around a hue and saturation grid, which is very
  fast for skin and foliage.
- **Blur palette** with a window and tracker: blur faces, license plates and screens (bg p309).
- Lessons: bg p272-318, cg p99-165.

## 5. Node basics (rm p3446-3518, cg p207-249)

| Do | Keys | Why |
|---|---|---|
| Add serial node after the current | Option-S | Next step in the chain |
| Add serial before the current | Shift-S | |
| Add a parallel node | Option-P | Two adjustments that blend; good for separate fixes |
| Add a layer node | Option-L | The lower node wins; composite modes |
| Add an outside node | Option-O | Grades everything outside the previous node's key, for example the background |
| Add node + circle / linear / polygon / curve window | Option-C / Option-Q / Option-G / Option-B | Faster secondaries |
| Disable or enable the selected node | Command-D | Before and after for one node |
| Reset the selected node | Shift-Home | |
| Reset the whole grade (keep nodes) | Command-Home | |

Connect nodes by dragging from an output (right side) to an input. The green triangle is RGB and
the blue one is the key/alpha. Delete a node by selecting it and pressing Delete (rm p3446).

## 6. Make shots match

- **Shot Match:** select the clips to fix, right-click the graded hero clip > **Shot Match to
  This Clip**. It gives a starting point, not a finished grade (rm p3183-3187).
- **Copy a grade:** select target clips, then middle-click the source thumbnail, or press **=**
  (one clip back) or **-** (two clips back) (rm p3425). Command-C / Command-V copies the
  current grade.
- **Stills (Gallery):** right-click the viewer > **Grab Still** (Option-Command-G). Later,
  right-click the still > **Apply Grade** (bg p331-333). Stills also serve as split-screen
  references. Stills in a **PowerGrade** album are available in every project (cg p272).
- **Groups:** select clips > right-click > **Add into a New Group**. Group pre-clip and post-clip
  node trees grade the whole group at once, for example all shots from one camera or
  scene (cg p300, cg p289-367).
- **Versions:** right-click a clip > Local Versions > Create New Version to try alternatives
  (rm p3418).

## 7. Looks, LUTs and film

- **LUT:** right-click a node > **LUT** > pick a camera or creative LUT. Put creative LUTs on a
  late node and lower the node's **Key Output Gain** (Key palette) to dial it in (cg p227). Install LUT files via
  Project Settings > Color Management > Open LUT Folder, then Update Lists (rm p3544-3551).
- **Timeline grade:** a look on the whole
  timeline: the two dots at the top of the Node Editor switch Clip and Timeline modes (rm p3468).
- Film looks: Resolve FX **Film Look Creator**, Film Grain and Halation are Studio. Free
  options are Split Tone, Vignette, Film Damage and ColorTone Diffuser (rm p3623-3638).
- Resolve 21 adds MultiMaster Trim, layer-list node view and 8-layer stacks (nf).

## 8. Noise, sharpening and beauty

- **Noise reduction** (Studio): Motion Effects palette with Temporal NR (frames: 2) plus Spatial
  NR, or Resolve FX Noise Reduction. Put it on the first node, before other corrections
  (rm p3583, cg p390-391).
- Sharpening: Blur palette, lower the Radius below its 0.50 default to sharpen; the palette's
  Sharpen mode adds finer controls (rm p3592). The Resolve FX Sharpen effects are Studio.
- Skin: qualifier + Blur palette softening (free), or Face Refinement and Beauty (Studio)
  (cg p144-163, rm p3674).

## 9. Before delivery

- Check every shot in **Lightbox** (top right) and play the timeline with scopes open
  (rm p3159, cg p438).
- Watch for legal levels and the skin-tone line, and judge on a calibrated or at least consistent
  display. On a Mac, turn on "Use Mac Display Color Profile for viewers" in Preferences so the
  viewer matches other apps (rm p110, p3127).
- **Gamut Limiter** or **Soft Clip** (Curves palette) tames illegal highlights (rm p3621).
