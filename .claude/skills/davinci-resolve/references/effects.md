# Effects, transitions, titles, nodes and audio FX

Complete catalogs come from the DaVinci Resolve 21 Reference Manual's chapter contents. The
number after each name is its Reference Manual PDF page, and **[S]** means Studio only. Search
an effect by name in any page with **Shift-Space**, or browse the Effects Library.

## Applying effects, page by page

- **Edit / Cut:** drag a filter from Effects > Open FX onto a clip. Its settings appear in
  Inspector > Effects; the trash icon removes it and the toggle bypasses it. To affect many clips,
  drop an **Adjustment Clip** (Effects > Toolbox > Effects) on a track above them and put the
  effect on it (rm p1177-1192). Copy effects with Command-C, then Paste Attributes
  (Option-V) on other clips. Remove Attributes takes them off.
- **Color:** drag a Resolve FX onto a node in the Node Editor, or onto empty space in it to get a
  standalone FX node. Effects that need a matte, such as Sky Replacement or Defocus Background,
  get the key from the node's qualifier, window or Magic Mask (rm p3555, cg p129).
- **Fusion:** each effect is a node. Select a node and press Shift-Space to insert after it. Resolve
  FX are also usable as Fusion nodes (rm p1868).
- **Fairlight / Edit audio:** drag Fairlight FX onto a clip (clip FX) or a track header (track
  FX), or add them in the Mixer's Effects slot (rm p4082).
- Every Resolve FX has a **Blend** slider at the bottom that mixes it back with the original
  (rm p3596). Effects menu (…) > Show Legacy Resolve FX restores retired versions (rm p3597).
- Hover-scrub a thumbnail in the Effects Library to preview it on the clip before applying.

## Which effect for which job

| Job | Free tool | Studio tool | Where |
|---|---|---|---|
| Zoom, pan, punch-in, Ken Burns | Inspector Transform with keyframes; Dynamic Zoom | Smart Reframe for 9:16 | rm p442, p978 |
| Shaky footage | Inspector > Stabilization (also on the Color page Tracker > Stabilizer) | | rm p946, p3567 |
| Picture in picture, split screen | Resolve FX Picture in Picture, Video Collage; Inspector Transform | | rm p3773, p3792 |
| Green screen | Resolve FX 3D Keyer (Edit); Delta Keyer or Ultra Keyer (Fusion); Despill | | rm p1244, p3642, p2565 |
| Blur faces or plates | Color page window + tracker + Blur palette; Resolve FX Mosaic Blur | Magic Mask v2 to track a person | bg p309, rm p3338 |
| Remove a logo or boom | Fusion Paint (clone); Patch Replacer is [S] | Object Removal, Patch Replacer | rm p2687, p3719, p3722 |
| Replace a sky | Resolve FX Sky Replacement with a qualifier key | | rm p3740, cg p118-133 |
| Background blur, depth of field | Defocus Background; Lens Blur is [S] | Depth Map, CineFocus, Lens Blur | rm p3732 |
| Glow, light rays, haze | Glow, Light Rays, Cinematic Haze | Lens Flare, Aperture Diffraction, Halation | rm p3654-3669 |
| Film look | Film Damage, Vignette, Split Tone, ColorTone Diffuser | Film Look Creator, Film Grain, Halation | rm p3623-3638 |
| Skin and face cleanup | Color Warper and qualifier | Face Refinement, Beauty, Blemish Removal | cg p144-163, rm p3674 |
| Video noise | Box or Gaussian blur at low Blend (weak) | Color page Motion Effects noise reduction, Resolve FX Noise Reduction | rm p3583, p3715 |
| Flicker (timelapse, LED lights) | none | Deflicker | rm p3711 |
| Speed ramps, slow motion | Retime controls and Retime Curve; smooth slow motion with Inspector > Retime and Scaling > Retime Process: Optical Flow, Motion Estimation: AI Speed Warp (heavy on the GPU) | | rm p1253-1266, p948, eg p456 |
| Freeze frame | Clip > Freeze Frame (Shift-R) | | rm p1254 |
| Lens distortion (GoPro, wide-angle) | Fusion Lens Distort node | Inspector > Lens Correction and Lens Distortion FX are Studio | rm p443, p3029, p3806 |
| Stylized looks | Mirrors, Edge Detect, Emboss, Scanlines, Prism Blur | Abstraction, Watercolor, Pencil Sketch | rm p3728-3749 |
| Animated text, lower thirds | Text+ title, Fusion Titles templates, L/M/R Lower 3rd | AI Animated Subtitles | rm p1215, p1281 |
| Glitch or impact transition | Fusion Transitions: Glitch, Camera Shake, Crash Zoom, Brightness Flash | | rm p1207 |

## Transitions (Effects > Toolbox > Video Transitions)

Default: Cross Dissolve, 1 second. Add it with **Command-T** on a selected edit point. Change the
standard transition by right-clicking any transition in the library > Set as Standard Transition.
Clips need **handles** (unused frames past the edit) or Resolve shortens the transition
(rm p1193-1201).

- **Dissolve:** Additive, Blur, Cross Dissolve (Video, Film, Additive, Subtractive, Highlights, Shadows styles), Dip to Color, Non-Additive, **Smooth Cut** (hides jump cuts in interviews with AI Speed Warp; use 2-6 frames) (rm p1202)
- **Iris:** Arrow, Cross, Diamond, Eye, Hexagon, Oval, Pentagon, Square, Triangle (rm p1203)
- **Motion:** Barn Door, Push, Slide, Split (rm p1204)
- **Shape:** Box, Heart, Star, Triangle Left, Triangle Right (rm p1205)
- **Wipe:** Band, Center, Clock, Edge, Radial, Spiral, Venetian Blind, X Wipe (rm p1206)
- **Fusion Transitions:** Brightness Flash, Camera Shake, Circles, Crash Zoom, Cross Dissolve, Drop Warp, Fall and Bounce, Film Strip, Flip 3D, Foreground Wipe, Glitch, Noise Dissolve, Paint On, Rotate, Rotate 90, Round and Down, Slice Push, Tunnel of Light, Warp, Zoom In, Zoom In and Out (rm p1207)
- **Resolve FX Transitions** (Open FX > Transitions): Burn Away and other heavier stylized transitions (rm p1209)
- **Audio Transitions:** Cross Fade 0 dB, +3 dB, -3 dB. Shift-T adds one at an audio edit. For a quick fade, drag the fade handle at the top corner of any clip (rm p1211, p1145)

## Titles and generators (Effects > Toolbox > Titles / Generators)

- **Titles:** Text (simple), **Text+** (Fusion-powered: shading, layout, write-on, per-character
  animation), L / M / R Lower 3rd, Scroll (end credits), and **Fusion Titles** (animated
  templates you can open on the Fusion page). In Resolve 21, Text+ and MultiText add a font
  browser with previews, spell checking and emoji or color fonts (rm p1215-1229, nf).
- Default title duration is 5 seconds; change it in Preferences > User > Editing (rm p1213).
- Save a styled title for reuse by dragging it from the timeline into the Media Pool (rm p1229).
- **Generators:** 10 Step, 100mV Steps, BT.2111 HLG and PQ bars, EBU / SMPTE Color Bars, Four
  Color Gradient, Grey Scale, Solid Color, Window, YCbCr Ramp. Solid Color is the only
  adjustable one; use it as a background or color flash (rm p1229-1230).
- **Effects** in the Toolbox: Adjustment Clip, Fusion Composition (an empty Fusion clip) and more.
- **Subtitles** are a separate track type. See [editing.md](editing.md#13-subtitles-and-captions).

## Full catalogs

<a id="resolve-fx"></a>

### Resolve FX (Open FX > Resolve FX)

- **Blur:** Box Blur (3599); CineFocus **[S]** (3599); Directional Blur (3605); Gaussian Blur (3606); Lens Blur **[S]** (3606); Mosaic Blur (3608); Radial Blur (3608); Zoom Blur (3609)
- **Color:** ACES Transform (3611); Chromatic Adaptation (3611); Color Compressor **[S]** (3612); Color Space Transform (3613); Color Stabilizer **[S]** (3615); Contrast Pop **[S]** (3616); DCTL **[S]** (3617); Dehaze **[S]** (3617); Despill (3618); False Color **[S]** (3619); Gamut Limiter (3621); Gamut Mapping **[S]** (3621); Invert Color (3622)
- **Film Emulation:** Camera Shake **[S]** (3624); ColorTone Diffuser (3625); Film Damage (3627); Film Grain **[S]** (3629); Film Look Creator **[S]** (3630); Flicker Addition (3634); Halation **[S]** (3635); Split Tone Effect (3637); Vignette (3638)
- **Generate:** Color Generator (3640); Color Palette **[S]** (3640); Grid (3640)
- **Key:** 3D Keyer (3642); Alpha Matte Shrink and Grow **[S]** (3647); HSL Keyer (3648); Luma Keyer (3651)
- **Light:** Aperture Diffraction **[S]** (3655); Cinematic Haze (3657); Glow (3660); Lens Flare **[S]** (3661); Lens Reflections **[S]** (3665); Light Rays (3667)
- **OpenColorIO:** OCIO CDL Transform (3671); OCIO Color Space (3671); OCIO Display (3672); OCIO File Transform (3672)
- **Refine:** Beauty **[S]** (3674); Blemish Removal **[S]** (3677); Custom Mixer (3678); Depth Map **[S]** (3680); Face Age Transformer **[S]** (3684); Face Refinement **[S]** (3686); Face Reshaper **[S]** (3694); Relight **[S]** (3696); UltraSharpen **[S]** (3727)
- **Revival:** Automatic Dirt Removal **[S]** (3705); Chromatic Aberration Removal **[S]** (3706); Dead Pixel Fixer **[S]** (3707); Deband **[S]** (3710); Deflicker **[S]** (3711); Dust Buster **[S]** (3713); Frame Replacer **[S]** (3715); Noise Reduction **[S]** (3715); Object Removal **[S]** (3719); Patch Replacer **[S]** (3722)
- **Sharpen:** Sharpen **[S]** (3725); Sharpen Edges **[S]** (3725); Soften and Sharpen **[S]** (3726)
- **Stylize:** Abstraction **[S]** (3729); Blanking Fill (3730); Defocus Background (3732); Drop Shadow (3734); Edge Detect (3734); Emboss (3737); Mirrors (3737); Pencil Sketch **[S]** (3738); Prism Blur (3739); Scanlines (3739); Sky Replacement (3740); Stylize **[S]** (3747); Tilt-Shift Blur **[S]** (3748); Watercolor **[S]** (3749)
- **Temporal:** Motion Blur **[S]** (3751); Motion Trails **[S]** (3751); Smear **[S]** (3752); Stop Motion (3753)
- **Texture:** Analog Damage **[S]** (3755); Detail Recovery **[S]** (3757); Fast Noise (3758); JPEG Damage (3760); Texture Pop **[S]** (3761)
- **Transform:** Match Move **[S]** (3765); Picture in Picture (3773); Surface Tracker **[S]** (3775); Transform (3790); Video Collage (3792)
- **Warp:** Dent (3806); Lens Distortion **[S]** (3806); Ripples (3807); Vortex (3807); Warper **[S]** (3808); Waviness (3813)

<a id="fusion-nodes"></a>

### Fusion nodes (Fusion page Effects Library > Tools; short name in brackets)

- **3D Nodes:** Alembic Mesh 3D [Abc] (1971); Bender 3D [3Bn] (1974); Camera 3D [3Cm] (1977); Cube 3D [3Cb] (1986); Custom Vertex 3D [3CV] (1988); Displace 3D [3Di] (1994); Duplicate 3D [3Dp] (1996); Extrude 3D [3Ex] (2001); FBX Exporter 3D [FBX] (2003); FBX Mesh 3D [FBX] (2006); Fog 3D [3Fo] (2008); Image Plane 3D [3Im] (2011); Locator 3D [3Lo] (2013); Merge 3D [3Mg] (2016); Override 3D [3Ov] (2017); Point Cloud 3D [3PC] (2019); Projector 3D [3Pj] (2023); Renderer3D [3Rn] (2028); Replace Material 3D [3Rpl] (2037); Replace Normals 3D [3RpN] (2039); Replicate 3D [3Rep] (2041); Ribbon 3D [3Ri] (2046); Shape 3D [3Sh] (2048); Soft Clip [3SC] (2051); Spherical Camera [3SC] (2053); Text 3D [3Txt] (2056); Transform 3D [3XF] (2066); Triangulate 3D [3Tri] (2069); UV Map 3D [3UV] (2070); Weld 3D [3We] (2073)
- **3D Light Nodes:** Ambient Light [3AL] (2087); Directional Light [3DL] (2089); DomeLight [3Do] (2092); Point Light [3PL] (2094); Spot Light [3SL] (2098)
- **3D Material Nodes:** Blinn [3Bl] (2106); Channel Boolean [3Bol] (2110); Cook Torrance [3CT] (2113); Material Merge 3D [3MM] (2118); Phong [3Ph] (2119); Reflect [3RR] (2124); Stereo Mix [3SMM] (2127); Ward [3Wd] (2128)
- **3D Texture Nodes:** Bump Map [3Bu] (2135); Catcher [3Ca] (2138); CubeMap [3Cu] (2140); Falloff [3Fa] (2143); Fast Noise Texture [3FN] (2145); Gradient 3D [3Gd] (2148); ReliefMap [3RM] (2151); Sphere Map [3SpM] (2153); Texture 2D [3Tx] (2155); Texture Transform [3TT] (2157)
- **Blur Nodes:** Blur [Blur] (2162); Defocus [Dfo] (2165); Directional Blur [DrBl] (2167); Glow [Glo] (2169); Sharpen [Shrp] (2172); Soft Glow [SGlo] (2174); Unsharp Mask [USM] (2177); Vari Blur [VBL] (2179); Vector Motion Blur [VMB] (2181)
- **Color Nodes:** Brightness Contrast [BC] (2204); Channel Booleans [Bol] (2207); Chromatic Adaptation [CrA] (2189); Color Auto Gain [AG] (2202); Color Corrector [CC] (2210); Color Curves [CCv] (2221); Color Gain [Clr] (2224); Color Matrix [CMx] (2229); Color Space [CS] (2233); Color Space Transform [CST] (2191); ACESTransform [ATr] (2187); Copy Aux [CpA] (2235); Gamut [Gmt] (2238); Gamut Limiter [GML] (2194); Gamut Mapping [GMp] (2196); Hue Curves [HCv] (2241); OCIO CDL Transform [OCT] (2243); OCIO Color Space [OCS] (2246); OCIO Display [OCD] (2248); OCIO File Transform [OCF] (2249); Revival Chromatic Aberration Removal [CAR] (2199); Set Canvas Color [SCv] (2251); White Balance [WB] (2253)
- **Composite Nodes:** Dissolve [DX] (2261); Merge [Mrg] (2264); MultiMerge [MMrg] (2273)
- **Deep Image Nodes:** dColorCorrector [dCC] (2280); dCrop [dCr] (2290); Deep to Image [DTI] (2291); Deep to Points [DTP] (2294); dHoldout [dHld] (2298); dMerge [dMg] (2299); dRecolor [dRc] (2300); dResize [dRz] (2302); dTransform [dXF] (2303); Image to Deep [ITD] (2305)
- **Deep Pixel Nodes:** Ambient Occlusion [SSAO] (2309); Depth Blur [DBl] (2312); Fog [Fog] (2314); Shader [Shd] (2316); Texture [Txr] (2319)
- **Effect Nodes:** Duplicate [Dup] (2325); Highlight [HIL] (2331); Hot Spot [Hot] (2334); Object Removal [ORm] (2341); Pseudo Color [PSCL] (2344); Rays [CIR] (2346); Shadow [SH] (2348); Trails [TRLS] (2350); TV [TV] (2356)
- **Film Nodes:** Cineon Log [Log] (2363); Film Grain [FGr] (2366); Grain [Grn] (2370); Light Trim [LT] (2373); Remove Noise [RN] (2375)
- **Filter Nodes:** Create Bump Map [CBu] (2381); CreateReliefMap [CRM] (2383); Custom Filter [CFlt] (2385); Erode Dilate Node [ErDl] (2390); Filter Node [Fltr] (2392); Rank Filter Node [RFlt] (2394)
- **Flow Nodes:** Sticky Note [NTE] (2400); Underlay [UND] (2401)
- **Flow Organizational Nodes:** Groups (2403); Macro (2404); Pipe Router (2405)
- **Fuses:** Fuses [Fus] (2408)
- **Generator Nodes:** Background [Bg] (2410); Day Sky [DS] (2413); Fast Noise [FN] (2416); Mandelbrot [MAN] (2419); MultiText [MTxT] (2421); Plasma [PLAS] (2429); Text+ [TXT+] (2431)
- **I/O Nodes:** Loader Node [LD] (2457); MediaIn Node [MI] (2465); MediaOut Node [MO] (2469); Saver Node [SV] (2473)
- **Krokodove Nodes:** Krokodove (2484)
- **Layer Nodes:** Layer Muxer [LMx] (2489); Layer Regex [LRx] (2490); Layer Remover [LRm] (2493); Swizzler [Swz] (2494)
- **LUT Nodes:** File LUT [FLU] (2503); LUT Cube Analyzer [LCA] (2505); LUT Cube Apply [LCP] (2506); LUT Cube Creator [LCC] (2507)
- **Mask Nodes:** B-Spline Mask [BSp] (2517); Bitmap Mask [Bmp] (2512); Ellipse Mask [Elp] (2521); Mask Paint [PNM] (2524); MultiPoly [MPly] (2527); Polygon Mask [Ply] (2529); Ranges Mask [RNG] (2534); Rectangle Mask [Rec] (2539); Triangle Mask [Tri] (2542); Wand Mask [Wnd] (2545)
- **Matte Nodes:** Alpha Divide [ADv] (2553); Alpha Multiply [AML] (2554); Chroma Keyer [CKy] (2555); Clean Plate (2560); Cryptomatte [Cry] **[S]** (2563); Delta Keyer (2565); Depth Map [DMp] (2573); Difference Keyer [DFK] (2576); Luma Keyer [LKy] (2579); Magic Mask [MagM] (2583); Matte Control [MAT] (2588); Primatte [Pri] (2593); Relight [RLT] (2606); Ultra Keyer [UKY] (2610)
- **Metadata Nodes:** Copy Metadata [Meta] (2621); Set Metadata [SMeta] (2622); Set Timecode [TCMeta] (2624)
- **Miscellaneous Nodes:** Auto Domain [ADoD] (2629); Change Depth [CD] (2631); Custom Tool [CT] (2632); Fields [FLDs] (2643); Frame Average [Avg] (2645); Keyframe Stretcher [KFS] (2646); Run Command [Run] (2649); Set Domain [DOD] (2652); SpeedWarp [SPDw] (2654); Switch [Swi] (2655); Time Speed [TSpd] (2657); Time Stretcher [TST] (2660); Wireless Link [Wire] (2663)
- **Optical Flow:** Optical Flow [OF] (2668); Repair Frame [REP] (2672); Smooth Motion [SM] (2674); Tween [Tw] (2676); Vector Denoise [VDn] (2679); Vector Transform [VXf] (2680); Vector Warp [VWp] (2682)
- **Paint Node:** Paint (2688)
- **Particle Nodes:** pAvoid [pAv] (2697); pBounce [pBn] (2699); pChangeStyle [pCS] (2701); pCustom [pCu] (2703); pCustomForce [pCF] (2707); pDirectionalForce [pDF] (2708); pEmitter [pEm] (2710); pFlock [pFl] (2715); pFollow [pFo] (2717); pFriction [pFr] (2719); pGradientForce [pGF] (2720); pImage Emitter [pIE] (2722); pKill [pKI] (2725); pMerge [pMg] (2726); pPoint Force [pPF] (2727); pRender [pRn] (2728); pSpawn [pSp] (2735); pTangent Force [pTF] (2737); pTurbulence [pTr] (2739); pVortex [pVt] (2740)
- **Position Nodes:** Volume Fog [VLF] (2755); Volume Mask [VLM] (2762); Z to World Pos [Z2W] (2766)
- **Resolve Connect:** External Matte Saver [EMS] (2773)
- **Shape Nodes:** sBoolean (2779); sBSpline [sBSp] (2782); sChangeStyle [sCS] (2783); sDuplicate (2785); sEllipse (2788); sExpand (2791); sGrid (2793); sJitter (2794); sMerge (2796); sNGon (2797); sOutline (2800); sPolygon [sPly] (2802); sRectangle (2806); sRender (2809); sStar (2812); sText [sTxt] (2815); sTransform (2816)
- **Stereo Nodes:** Anaglyph [ANA] (2821); Combiner [Com] (2825); Disparity [Dis] (2827); Disparity To Z [D2Z] (2830); Global Align [GA] (2834); New Eye [NE] (2837); Splitter [Spl] (2840); Stereo Align [SA] (2841); Z To Disparity [Z2D] (2846)
- **Tracking Nodes:** Camera Tracker [CTra] (2854); Planar Tracker Node [PTRA] (2870); Surface Tracker [SFt] (2880); Tracker [Tra] (2889)
- **Transform Nodes:** Camera Shake [CSh] (2909); Crop [Crp] (2912); DVE [DVE] (2915); Letterbox [LBX] (2918); Planar Transform [PXF] (2921); Resize [Rsz] (2923); Scale [SCL] (2926); Transform [XF] (2929)
- **USD Nodes:** uCamera [uCa] (2939); uCatcher [uCa] (2942); uDisk Light [uDi] (2981); uDistant Light [uDL] (2983); uDome Light [uDo] (2984); uDuplicate [uDp] (2945); uExport [uEx] (2950); uImage Plane [uIm] (2951); uLoader [uLd] (2952); uMaterialX [uMX] (2954); uMerge [uMg] (2955); uProjector [uPj] (2956); uRectangle Light [uRL] (2986); uRenderer [uRn] (2961); uReplaceMaterial [uRM] (2965); uCylinder Light [uCL] (2980); uNormalMap [uNm] (2990); uShader [uSd] (2991); uShape [uSh] (2967); uSphere Light [uSL] (2988); uSwitch [uSw] (2971); uTexture [uTx] (2994); uTextureTransform [uTXF] (2995); uTransform [uXF] (2973); uVariant [uVa] (2975); uVisibility [uVis] (2977); uVolume [uVo] (2978)
- **VR Nodes:** Immersive Patcher [ImP] (2999); Lat Long Patcher [LLP] (3001); PanoMap [PAM] (3003); Spherical Camera [3SC] (3005); Spherical Stabilizer (3005)
- **Warp Nodes:** Coordinate Space [CdS] (3011); Corner Positioner [CPn] (3013); Dent [Dnt] (3015); Displace [Dsp] (3017); Drip [DRP] (3019); Grid Warp [Grd] (3022); Lens Distort [Lens] (3029); Perspective Positioner [PPn] (3032); Vector Distortion [Dst] (3033); Vortex [Vtx] (3036)

### Fusion modifiers (right-click a parameter > Modify With)

Anim Curves (3043); B-Spline (3047); Bézier Spline (3045); Calculation (3047); CoordTransform Position (3050); Cubic Spline (3051); Custom Poly (3051); Expression (3053); Fairlight Animator (3060); From Image (3058); Gradient Color (3061); Key Stretcher Modifier (3062); MIDI Extractor (3063); Natural Cubic Spline (3066); Offset (Angle, Distance, Position) (3067); Path (3070); Perturb (3072); Probe (3074); Publish (3076); Resolve Parameter (3076); Shake (3077); Track (3078); Vector Result (3080); XY Path (3082)

<a id="fairlight-fx"></a>

### Fairlight FX (Effects Library > Audio FX > Fairlight FX)

Ambisonics Meter (4097); Chain FX (4097); Chorus (4099); De-Esser (4101); De-Hummer (4102); Delay (4103); Dialogue Leveler (4091); Dialogue Processor (4104); Dialogue Separator **[S]** (4093); Distortion (4105); Ducker (4094); Echo (4107); EQ - Fairlight EQ (4108); Flanger (4110); Foley Sampler (4111); Frequency Analyzer (4115); Gain (4115); LFE Filter (4115); Limiter (4116); Meter (4118); Modulation (4118); Multiband Compressor (4120); Music Remixer **[S]** (4096); Noise Reduction (4121); Phase Meter (4122); Pitch (4123); Reverb (4123); Soft Clipper (4125); Stereo Fixer (4126); Stereo Width (4127); Surround Analyzer (4127); Vocal Channel (4128); Voice Isolation **[S]** (4096)

<a id="studio-only"></a>

### Studio-only, by area

- **DaVinci Resolve Interface:** Video Clean Feed (62)
- **Setup and Workflows:** HDR mastering (250); Generate HDR Light Level Report (291); Super Scale upscaling (297)
- **Ingest and Organize Media:** IntelliSearch (409); Slate Finder and Slate ID (426); Audio Classification for Clips (428); Motion DeBlur (471); Scene Cut Detection on the Timeline (550)
- **Photo:** Capture (645)
- **Cut:** Scene Cut Detection in the Cut Timeline (709); Create Subtitles from Audio (723); Audio Transcription and Text Based Editing (734); Smart Reframe (792); Voice Isolation (794); Music Remixer (796); Music Editor (797); Dialogue Separator Track FX (798); Beat Detector (801); Dialogue Matcher (801); Audio Assistant (802); Voice Convert (803); Speech Generator (807)
- **Edit:** Smart Reframe (978); Audio Transcription (1018); Detect Speakers During Transcription (1024); Export Audio Transcriptions with Speaker and Timecode Information (1026); IntelliScript for Creating Timelines from Scripts (1027); Text-Based Video Editing (1028); Multicam SmartSwitch (1070); Dialogue Separator Track FX (1150); Beat Detector (1153); Dialogue Matcher (1153); Audio Assistant (1154); Voice Convert (1160); Speech Generator (1164); Voice Isolation (1146); Music Remixer (1148); Music Editor (1148)
- **Editing Effects and Transitions:** Smart Reframe (1246); Create Subtitles from Audio (1274); AI Animated Subtitles (1281)
- **Fusion Fundamentals:** Using Multilayer Nodes (1457); Viewing Multilayer Files (1515)
- **Fusion Page Effects:** Deep Image Compositing Toolset (2280); Cryptomatte [Cry] (2563); Vector Warping Toolset (2679); Fusion VR 180 Support (2999)
- **Color:** Magic Mask v2 (3339); IntelliTrack AI Point Tracker (3375)
- **Color Page Effects:** IntelliTrack AI Point Tracker (3566); Motion Effects Palette (3583)
- **Resolve FX Overview:** CineFocus (3599); Lens Blur (3606); Color Compressor (3612); Color Stabilizer (3615); Contrast Pop (3616); DCTL (3617); Dehaze (3617); False Color (3619); Gamut Mapping (3621); Camera Shake (3624); Film Grain (3629); Halation (3635); Film Look Creator (3630); Color Palette (3640); Alpha Matte Shrink and Grow (3647); Aperture Diffraction (3655); Lens Reflections (3665); Lens Flare (3661); Beauty (3674); Blemish Removal (3677); Depth Map (3680); Face Reshaper (3694); Relight (3696); Face Age Transformer (3684); Face Refinement (3686); UltraSharpen (3727); Dust Buster (3713); Automatic Dirt Removal (3705); Chromatic Aberration Removal (3706); Frame Replacer (3715); Noise Reduction (3715); Dead Pixel Fixer (3707); Object Removal (3719); Deband (3710); Deflicker (3711); Patch Replacer (3722); Sharpen (3725); Sharpen Edges (3725); Soften and Sharpen (3726); Abstraction (3729); Pencil Sketch (3738); Stylize (3747); Tilt-Shift Blur (3748); Watercolor (3749); Motion Blur (3751); Motion Trails (3751); Smear (3752); Analog Damage (3755); Detail Recovery (3757); Texture Pop (3761); Match Move (3765); Surface Tracker (3775); Lens Distortion (3806); Warper (3808)
- **Fairlight:** AI Create ADR Cues (3919); Remove Silence (3945); AI Checkerboard to New Tracks (3946); Voice Convert (3972); Speech Generator (3976); AI Audio Assistant (4045); Dialogue Separator (4093); Music Remixer (4096); Voice Isolation (4096); Surround Buses in Fairlight (4159); Object-Based Format Support (4159); Auro-3D Support (4159); B-Chain Support for Audio Monitoring (4164)
- **Deliver:** IMF (4191); Native IMF Encoding and Decoding (4219); Native Unencrypted DCP Encoding and Decoding (4221)
- **Project Libraries, Collaborative, and Remote Workflows:** DaVinci Remote Monitor (4345)
- **Immersive and VR:** VR180 and VR360 Standard Immersive Workflow Support (4353)
- **Advanced Workflows:** DaVinci Resolve Renderer Plugin for OFX VFX Applications (4411); Workflow Integrations in DaVinci Resolve (4418); Codec Plugins (4420)
