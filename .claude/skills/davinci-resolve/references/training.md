# Official training map

Source: Blackmagic Design's training page,
https://www.blackmagicdesign.com/products/davinciresolve/training (studied December 2026).
Everything there is free. The current software is **DaVinci Resolve 21**; the free version is a
download, and **Studio** costs US$295. The books are written for **Resolve 20**, but almost all
of it still applies; new 21 features are in [whats-new-21.md](whats-new-21.md).

## The six free books (PDF, also sold in print on Amazon)

Each book comes with downloadable **lesson files** (projects and media) and an **online exam**.
Pass it for a Blackmagic certificate. The exams are online, about an hour with around 50
questions. `scripts/fetch_docs.sh` downloads the PDFs (codes in brackets).

| Book [code] | Pages | Who it's for |
|---|---|---|
| The Beginner's Guide to DaVinci Resolve 20 [bg] | 643 | anyone new: edit, color, audio, Fusion and delivery on one project |
| The Editor's Guide to DaVinci Resolve 20 [eg] | 659 | editing in depth: trimming, multicam, organization, AI, effects, audio, delivery |
| The Colorist Guide to DaVinci Resolve 20 [cg] | 496 | grading: balance, matching, secondaries, nodes, groups, raw, delivery |
| The Fairlight Audio Guide to DaVinci Resolve 20 [fa] | 773 | sound editing, VO and ADR, repair, sound design, mixing, delivery, immersive |
| The Visual Effects Guide to DaVinci Resolve 20 [vfx] | 223 | Fusion basics: split screens, sky and sign replacement, green screen, titles |
| Advanced Visual Effects in DaVinci Resolve 20 [avfx] | 229 | Fusion 3D: scenes, green screen, particles (rain), camera tracking, USD |

The **Reference Manual [rm]** (Resolve 21, about 4,450 pages) is the complete manual for every
feature, and the **New Features Guide [nf]** covers 21.

**Page numbers:** this skill cites **PDF page numbers** (what a PDF viewer's page box shows). In
the books the printed page number is about 21-27 lower, depending on the book, because the
front matter is not counted. `find.py` shows both. The Reference Manual's printed numbers match its PDF pages.

## Book lessons with PDF page ranges

**Beginner's Guide (bg):**
1. Editing a Rough Cut (26-92)
2. Finessing the Rough Cut (94-164)
3. Audio Editing and Quick Export (166-204)
4. An Introduction to Color Correction (206), then Primary Color Corrections (214-270)
5. Secondary Adjustments (272-318)
6. Finishing and Management (320-358)
7. Project Setup and Preferences (360-440)
8. An Introduction to Fairlight (442-516)
9. An Introduction to Fusion (518-566)
10. Delivery and Media Management (568-624)

**Editor's Guide (eg):**
1. Building the Rough Cut (24-96)
2. Refining the Rough Cut (98-170)
3. Cutting a Dramatic Scene (172-218)
4. Multicamera Editing (220-266)
5. Project Organization (268-344)
6. AI Workflows (346-410)
7. Edit Page Effects (412-496)
8. Audio Editing (498-566)
9. Delivering Projects (568-640)

**Colorist Guide (cg):**
- Interface Review (21-26)
1. Balancing Footage (29-69)
2. Creating Color Continuity (71-97)
3. Correcting and Enhancing Isolated Areas (99-165)
4. Conforming an XML Timeline (169-205)
5. Mastering Node Trees (207-249)
6. Managing Grades Across Clips and Timelines (251-285)
7. Using Groups (289-367)
8. Adjusting Image Properties (369-405)
9. Setting Up Raw Projects (407-435)
10. Delivering Projects (437-473)
- Appendix: panels (475), Mac setup (481)

**Fairlight Audio Guide (fa):**
1. Building a Soundtrack (28-105)
2. Editing Dialogue Tracks (108-186)
3. Editing Sound Effects and Music (188-271)
4. Recording Voiceover, ADR and the Foley Sampler (274-337)
5. Balancing Clips and Panning Tracks (340-391)
6. Audio Repairs (394-442)
7. Fairlight FX for Creative Sound Design (444-499)
8. Groups, Busses and Nested Timelines (502-560)
9. Mixing and Sweetening (562-639)
10. Finishing and Delivering (642-667)
11. Immersive Audio (670-751)

**Visual Effects Guide (vfx):**
1. Learning the Fusion Page (22-50)
2. Split Screens (52-78)
3. Replacing a Sky (80-106)
4. Replacing Signs and Screens (108-130)
5. Green-Screen (132-158)
6. Title Animations (160-188)
7. Keyframes and Modifiers (190-212)

**Advanced Visual Effects (avfx):**
1. Creating a 3D Scene (20-58)
2. Green-Screen Workflow (60-102)
3. Creating a Rainy Day (104-146)
4. 3D Camera Tracking (148-178)
5. Compositing 3D with USD (180-218)

Each lesson ends with a **Lesson Review** quiz, which is good self-test material.
Section-level contents are in `manual-index.tsv`: `scripts/find.py --toc eg "multicam"`.

## Training videos (free, each with a project file)

These were made for an earlier version (Resolve 17 era), so menus may differ a little. They are
downloads from the training page, not streams. This skill catalogs them but has **not watched
them**. Point a learner to the right one, then teach the steps from the current manuals.

| Area | Video | Length | Covers |
|---|---|---|---|
| Edit | Introduction to Editing, Part 1 | 1h 09m | editing tools and techniques |
| Edit | Introduction to Editing, Part 2 | 44m | trim edits, match frame, replace, audio mix, effects, transitions, titles |
| Edit | Multicam Editing | 32m | sync angles in the timeline, two-camera and music multicam |
| Edit | Visual Effects in the Edit Page | 30m | travelling mattes, green screen, sign replacement |
| Color | Introduction to Color | 1h 33m | primaries, secondaries, scopes, balancing |
| Color | Advanced Color | 57m | color management, node structure, RAW, tracking, Magic Mask |
| Color | DaVinci Resolve Mini Panel | 31m | grading with the hardware panel |
| Color | Delivering Content | 19m | presets, render queue, online delivery |
| Color | Color Management | 31m | why and how, systems and settings |
| Fairlight | Introduction to Audio | 1h 28m | navigation, levels, editing, dialogue repair |
| Fairlight | Introduction to Sound Design | 58m | clip and track levels, spotting with markers, sound library, effects |
| Fairlight | Introduction to Mixing | 1h 16m | pan, EQ, dynamics, buses, automation, delivery |
| Fairlight | Recording VO and ADR | 47m | mic setup, voiceover, ADR |
| Fairlight | Working with Audio Track Layers | 30m | comping multiple takes |
| Fairlight | Channel Mapping and Linked Groups | 23m | multichannel audio |
| Fairlight | Dolby Atmos Integration | 48m | an immersive mix |
| Fusion | Introduction to Fusion | 58m | nodes, compositing, tracking, keying |
| Fusion | Basic Compositing | 59m | combining takes, sky replacement with the luma keyer |
| Fusion | Motion Graphics in Fusion | 1h 08m | 3D workspace, shapes, cameras, lights, rendering |
| Fusion | 3D Compositing in Fusion | 1h 14m | 3D camera tracking, paint out objects |

The page also lists certified trainers and training partners (classroom, online and academic).

## Learning paths to suggest

- **"I'm brand new" / YouTube creator:** bg Lessons 1-3 (edit, audio, Quick Export), then
  Lesson 4 (primary color) and Lesson 10 (delivery). Videos: Intro to Editing Parts 1-2, then Intro
  to Color. Practice: re-edit one of their own videos. Total about 15-25 hours.
- **Editor going deeper:** eg Lessons 1-4, then 7 (effects) and 9; multicam if they film
  podcasts.
- **Better-looking footage:** bg Lessons 4-6, then cg Lessons 1-3 and 5. Videos: Intro to Color,
  Color Management, Advanced Color.
- **Better audio:** bg Lesson 8, then fa Lessons 2, 5, 6 and 9-10. Videos: Intro to Audio,
  Intro to Mixing.
- **Motion graphics and VFX:** bg Lesson 9, then vfx Lessons 1, 2, 6 and 7, then avfx.
- **Certificate:** finish a book's lessons and reviews, then take its online exam.
