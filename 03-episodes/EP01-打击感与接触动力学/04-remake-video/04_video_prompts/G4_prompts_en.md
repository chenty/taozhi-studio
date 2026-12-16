# Video Generation Unit `G4` (`EN` · Shots `#13–#16`)

| Unit | Film Shots | Global Window | Local Window | HappyWan Target | Entry → Exit Handoff |
| :---: | :--- | :--- | :--- | :--- | :--- |
| `G4` | `#13–#16` | `11.433–14.667s` | `0.000–3.234s` | `4s` (`720p`, `16:9`, trim to `3.234s`) | Hard cut into fantasy battleground → ends mid-shot on `CHR-03` firing sci-fi rifle (`#16`) for seamless same-camera continuation in `G5`. |

## ASSET BINDINGS
- `@Image1` = `[Shot #13 | CHR-04b + LOC-03 Cloudtop Archway Army]` (`99_renders/keyframes/shot_013.png`)
- `@Image2` = `[Shot #14 | CHR-04b Horned Warriors Hit by Crossed Lasers]` (`99_renders/keyframes/shot_014.png`)
- `@Image3` = `[Shot #15 | CHR-04c Violet-Winged Demon Pierced]` (`99_renders/keyframes/shot_015.png`)
- `@Image4` = `[Shot #16 | CHR-03 Ponytail Riflewoman Muzzle Flash]` (`99_renders/keyframes/shot_016.png` — Verified)

## Prompt

```text
## [GLOBAL]
Generation unit G4, local 0.000s–3.234s, covering film shots #13–#16. Hard cuts demonstrating Contact Dynamics (impact point, force vector, momentum transfer):
- STYLE & RENDER: Borderless 3D CG dark-fantasy & sci-fi anime battle render, sharp laser blooms, metallic impact sparks, sunset rim backlight on hair.
- ASSET BINDINGS: @Image1 [Shot #13], @Image2 [Shot #14], @Image3 [Shot #15], @Image4 [Shot #16].
- PACING RHYTHM: 0.000s–0.567s (#13) / 0.567s–2.000s (#14) / 2.000s–2.833s (#15) / 2.833s–3.234s (#16).
- PROP STATE: @Image4 heavy rifle braced atop rubble cover with active red laser sight and muzzle blast.
- ACTING & BEHAVIOR: At #14, right horned warrior collapses violently forward into camera due to laser momentum transfer; at #15, winged demon spasms backward when pierced; at #16, CHR-03 leans forward absorbing initial trigger kick.
- VFX & PHYSICS FORMULA (1.mp4 Dual-Engine): Reinforce Contact Dynamics and environmental feedback—all motion obeys physical causality; contact points produce momentum transfer, reaction force, inertial feedback (recoil, knockback, impact micro-pause), and secondary motion (hair, cloth folds, water splash, debris, ground cracks) matching force vector, mass, velocity, and material properties. Enforce Lighting Interaction consistency—light sources dynamically drive real-time direct illumination, dynamic shadows, specular material reflections, and color spill with temporal consistency and spatial continuity synchronized to subject motion.
- AI-VFX-PROMPTER ENHANCEMENT (Cat 1 Crossing Lasers + Collision Sparks): At #13–#15, white-core violet lasers carry crisp emissive falloff halos, bursting into dense curl-noise metallic spark showers at armor entry/exit points, throwing violet color spill onto smoke and dark armor edges; at #16, muzzle blast launches directional orange-white fireball and stretched high-velocity ember streaks.
- SOUND & SCREEN TEXT: Searing laser sweeps, metallic armor impacts, heavy sniper shot. Zero screen text.

[Shot 1] (0.000s–0.567s) Reference @Image1: 84° low-angle wide shot 8 meters back beneath the golden backlit Chinese stone arch as a horizontal purple laser slices past silhouetted horned warriors and hovering winged demons.
[Shot 2] At 00.567s, hard cut to @Image2: 47° slightly high-angle medium shot 3.5 meters out as intersecting purple-white lasers punch cleanly through two horned obsidian warriors, throwing sparks and knocking the right warrior violently forward straight toward the camera lens.
[Shot 3] At 02.000s, hard cut to @Image3: 47° low-angle medium shot 4.5 meters out as a razor-sharp vertical violet laser pierces straight through the hovering bat-winged demon, snapping its back and wings with violent recoil inertia.
[Shot 4] At 02.833s, hard cut to @Image4: 29° medium close-up 3.5 meters out in warm golden sunset backlight; CHR-03 braces her heavy sci-fi rifle behind broken concrete cover, red laser locked on target as blinding orange muzzle fire erupts from the barrel tip.
```
