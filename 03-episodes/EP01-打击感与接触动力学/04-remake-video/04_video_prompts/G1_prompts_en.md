# Video Generation Unit `G1` (`EN` · Shots `#01–#04`)

| Unit | Film Shots | Global Window | Local Window | HappyWan Target | Entry → Exit Handoff |
| :---: | :--- | :--- | :--- | :--- | :--- |
| `G1` | `#01–#04` | `0.000–3.533s` | `0.000–3.533s` | `4s` (`720p`, `16:9`, trim to `3.533s`) | Cold open on foggy wasteland rails → ends on `CHR-07` bracing cyan sword against quadruped mech on wet concrete. |

## ASSET BINDINGS
- `@Image1` = `[Shot #01 | LOC-01 Overcast Wasteland Railway]` (`99_renders/keyframes/shot_001.png`)
- `@Image2` = `[Shot #02 | CHR-02 Cream Combat Mech Climbing]` (`99_renders/keyframes/shot_002.png`)
- `@Image3` = `[Shot #03 | LOC-01 Mechanical Tentacles Puddle]` (`99_renders/keyframes/shot_003.png`)
- `@Image4` = `[Shot #04 | CHR-07 + PRP-05 Blue Sword Confrontation]` (`99_renders/keyframes/shot_004.png`)

## Prompt (`[GLOBAL]` + Hard Cuts)

```text
## [GLOBAL]
Generation unit G1, local 0.000s–3.533s, covering film shots #01–#04. Follow the planned hard cuts and preserve cool overcast 3D CG anime-cinematic lighting throughout:
- STYLE & RENDER: Borderless high-detail 3D CG sci-fi anime film render, weathered metallic surfaces, wet concrete reflections, physical water splash and cloth secondary motion, cool overcast slate grading with crisp rim highlights.
- ASSET BINDINGS: @Image1 [Shot #01], @Image2 [Shot #02], @Image3 [Shot #03], @Image4 [Shot #04].
- PACING RHYTHM: Rapid four-shot opening hook (0.00s–1.10s / 1.10s–2.13s / 2.13s–2.97s / 2.97s–3.53s).
- PROP STATE: @Image4 cyan energy sword stays gripped in both hands of the hoodie girl, tip braced into wet concrete against the quadruped mech.
- ACTING & BEHAVIOR: Pure physical exertion and momentum transfer under force—heavy hydraulic mech grip climbing concrete, pressurized water burst, low-center bracing stance absorbing impact. No exaggerated facial reactions.
- VFX & PHYSICS FORMULA (1.mp4 Dual-Engine): Reinforce Contact Dynamics and environmental feedback—all motion obeys physical causality; contact points produce momentum transfer, reaction force, inertial feedback (recoil, knockback, impact micro-pause), and secondary motion (hair, cloth folds, water splash, debris, ground cracks) matching force vector, mass, velocity, and material properties. Enforce Lighting Interaction consistency—light sources dynamically drive real-time direct illumination, dynamic shadows, specular material reflections, and color spill with temporal consistency and spatial continuity synchronized to subject motion.
- AI-VFX-PROMPTER ENHANCEMENT (Cat 1 Energy + Cat 4 Multi-Scale Fluid + Cat 6 Fracture): 60/30/10 palette (60% slate overcast ruins / 30% weathered cream armor & cloth / 10% emissive white-core cyan). At #02, hydraulic clamp sheds tiny concrete dust & pressurized vent mist illuminated by chest cyan bloom; at #03, multi-scale FLIP water plumes (dense water wall + translucent white foam + airborne droplet spray); at #04, blade strike triggers white-core cyan ribbon trail, brief 1-frame impact contrast flash, multi-scale concrete splinters bouncing outward, curl-noise cyan-orange sparks, and radial water-mist shockwave.
- SOUND & SCREEN TEXT: Mechanical hydraulics, wet rail ambience, water splash burst, sharp energy blade clash. Off-screen voiceover and title cards added in post-production; zero screen text in video.

[Shot 1] (0.000s–1.100s) In the first visible frame, establish the wet abandoned railway tracks from @Image1. 84° low-angle wide shot 0.8 meters above the rails pushing rapidly forward through grey mist, racking focus from soft foreground bokeh to sharp rusted steel tracks and distant power pylons.
[Shot 2] At 01.100s, hard cut to @Image2: 47° medium eye-level push-in 3.5 meters from the cream humanoid mech as both hydraulic hands lock onto the wet concrete wall rim and haul its armored torso upward, chest cyan core glowing steadily.
[Shot 3] At 02.133s, hard cut to @Image3: 84° wide eye-level shot panning gently left as black segmented mechanical tentacles erupt violently upward out of the flooded concrete yard, throwing crisp water droplets outward while aircraft glide past the overpass.
[Shot 4] At 02.967s, hard cut to @Image4: 47° low-angle close shot 1.8 meters out with subtle impact camera shake as the cream-hoodie girl plants her glowing cyan sword into damp concrete to absorb the charging white quadruped mech's momentum, casting cool blue reflections across wet puddles.
```
