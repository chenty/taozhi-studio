# Video Generation Unit `G7` (`EN` · Shots `#25–#28`)

| Unit | Film Shots | Global Window | Local Window | HappyWan Target | Entry → Exit Handoff |
| :---: | :--- | :--- | :--- | :--- | :--- |
| `G7` | `#25–#28` | `21.167–29.767s` | `0.000–8.600s` | `9s` (`720p`, `16:9`, trim to `8.600s`) | Hard cut in on `CHR-05` broadsword swing (`#25`) → `#26–#27` sparks brace (post overlays UI at `2.43s`) → exits `#28` high-altitude arena zoom-out. |

## ASSET BINDINGS
- `@Image1` = `[Shot #25 | CHR-05 + PRP-02 Clockwork Broadsword Windup]` (`99_renders/keyframes/shot_025.png`)
- `@Image2` = `[Shot #26/#27 | CHR-05 Gritted-Teeth Sparks Parry Backdrop]` (`99_renders/keyframes/shot_026.png` — Verified)
- `@Image3` = `[Shot #28 | CHR-04b/c + LOC-03 Laser-Web Circular Arena]` (`99_renders/keyframes/shot_028.png`)

## Prompt

```text
## [GLOBAL]
Generation unit G7, local 0.000s–8.600s, covering film shots #25–#28. Hard cuts transitioning from weapon inertia & spark parry (serving as backdrop for #27 UI overlay) to massive multi-warrior laser-grid arena:
- STYLE & RENDER: Borderless 3D CG anime & dark-fantasy battle render, blazing molten gold sparks, sharp hair & pleated skirt aerodynamic inertia, intersecting white-violet laser blooms across stone arena.
- ASSET BINDINGS: @Image1 [Shot #25], @Image2 [Shot #26/#27], @Image3 [Shot #28].
- PACING RHYTHM: 0.000s–1.367s (#25 swing windup) / 1.367s–2.300s (#26 fierce spark parry) / 2.300s–5.233s (#27 slow-motion sparks drift) / 5.233s–8.600s (#28 sweeping high-angle arena pull-back).
- PROP STATE: @Image1/@Image2 white mechanical gear broadsword locked in both hands of CHR-05, molten orange core pulsing intensely.
- ACTING & BEHAVIOR: At #25, CHR-05 twists torso driving broadsword mass forward while skirt pleats lag behind. At #26–#27, grits teeth absorbing heavy blade clash as hot sparks stream past her cheek; #27 shifts into smooth slow-motion drift so post-production UI stays readable.
- VFX & PHYSICS FORMULA (1.mp4 Dual-Engine): Reinforce Contact Dynamics and environmental feedback—all motion obeys physical causality; contact points produce momentum transfer, reaction force, inertial feedback (recoil, knockback, impact micro-pause), and secondary motion (hair, cloth folds, water splash, debris, ground cracks) matching force vector, mass, velocity, and material properties. Enforce Lighting Interaction consistency—light sources dynamically drive real-time direct illumination, dynamic shadows, specular material reflections, and color spill with temporal consistency and spatial continuity synchronized to subject motion.
- AI-VFX-PROMPTER ENHANCEMENT (Cat 6 120fps Slow-Mo Sparks + Cat 7 Radial Flash + Cat 1 Laser Grid): At #25–#27, molten broadsword sweeps glowing amber-white core ribbon; #26 erupts radial B&W impact rays into dense curl-noise gold sparks rebounding toward lens; #27 shifts into 120fps high-speed slow-motion so glowing embers glide clearly; at #28, criss-crossing white-violet lasers light every flagstone crack.
- SOUND & SCREEN TEXT: Heavy broadsword metallic clang, sizzling embers, distant laser barrage hum. Zero screen text.

[Shot 1] (0.000s–1.367s) Reference @Image1: 29° low-angle close shot 2.5 meters out in front of giant clockwork ruins; CHR-05 swings her fiery mechanical broadsword forcefully from right to left then drives back forward, pleated skirt and brown hair streaming with rotational lag.
[Shot 2] At 01.367s, hard cut to @Image2: 29° close shot 2.2 meters out with subtle impact shake; CHR-05 locks both hands onto her blazing broadsword gripping tight with gritted teeth against a heavy collision as dense golden-orange sparks spray diagonally toward camera. (Post adds 0.4s radial B&W flash at cut.)
[Shot 3] At 02.300s, slow smoothly into slow-motion continuation of @Image2: glowing sparks drift gracefully behind CHR-05 bracing her sword, maintaining clean depth and motion as an unobstructed slow-mo backdrop.
[Shot 4] At 05.233s, hard cut to @Image3: 84° high-angle aerial shot 15 meters up pulling steadily further back over the cloudtop circular stone arena as dozens of dark-armored warriors brace under dozens of intersecting white-violet laser beams and circling winged demons.
```
