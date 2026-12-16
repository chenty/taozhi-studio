# Video Generation Unit `G5` (`EN` · Shots `#17–#20`)

| Unit | Film Shots | Global Window | Local Window | HappyWan Target | Entry → Exit Handoff |
| :---: | :--- | :--- | :--- | :--- | :--- |
| `G5` | `#17–#20` | `14.667–17.467s` | `0.000–2.800s` | `3s` (`720p`, `16:9`, trim to `2.800s`) | Continuous same-camera lock from `G4` Shot `#16` (`CHR-03`); settles back on rifle scope at end before hard cut to `G6`. |

## ASSET BINDINGS
- `@Image1` = `[Shot #16–#20 | CHR-03 Ponytail Riflewoman Continuous Recoil Setup]` (`99_renders/keyframes/shot_016.png` — Verified)

## Prompt

```text
## [GLOBAL]
Generation unit G5, local 0.000s–2.800s, covering film shots #17–#20. Continuous single-camera recoil sequence strictly preserving @Image1 framing, wardrobe, lighting, and rifle geometry:
- STYLE & RENDER: Borderless 3D CG anime sci-fi render, golden sunset rim light, vivid orange muzzle fireballs, fast glowing spark streaks, warm floating dust motes.
- ASSET BINDINGS: @Image1 [CHR-03 & PRP-01 Locked Continuous Frame].
- PACING RHYTHM: 0.000s–0.400s (#17 initial recoil brace) / 0.400s–0.667s (#18 re-aim pause) / 0.667s–0.800s (#19 peak fireball blast) / 0.800s–2.800s (#20 recoil head-snap & secondary hair settle). (Post-production inserts 2-frame B&W impact flash at #17.)
- PROP STATE: Heavy sci-fi rifle remains anchored on broken concrete cover with red laser beam intact.
- ACTING & BEHAVIOR: Physical Newton third-law recoil—CHR-03 tightens shoulders to press the stock down during rapid fire; at peak blast, her head and jaw jerk slightly backward under recoil before snapping eyes straight back to the optic while wind-blown ponytail settles naturally.
- VFX & PHYSICS FORMULA (1.mp4 Dual-Engine): Reinforce Contact Dynamics and environmental feedback—all motion obeys physical causality; contact points produce momentum transfer, reaction force, inertial feedback (recoil, knockback, impact micro-pause), and secondary motion (hair, cloth folds, water splash, debris, ground cracks) matching force vector, mass, velocity, and material properties. Enforce Lighting Interaction consistency—light sources dynamically drive real-time direct illumination, dynamic shadows, specular material reflections, and color spill with temporal consistency and spatial continuity synchronized to subject motion.
- AI-VFX-PROMPTER ENHANCEMENT (Cat 7 2D Impact Flash + Cat 1 Continuous Ember Collision): At #17, weave crisp high-contrast B&W negative impact flash frame synced to muzzle blast peak while preserving exact rifle perspective; at #19–#20, multi-layered muzzle fireball sheds fast directional spark streaks bouncing off broken concrete rubble with glowing warm afterglow.
- SOUND & SCREEN TEXT: Punchy gunfire thuds, shell clink, settling debris dust. Zero screen text.

[Shot 1] (0.000s–2.800s continuous same-angle evolution from @Image1) Maintain exact 29° medium close-up camera framing from @Image1. 0.000s–0.400s: CHR-03 presses the rifle firmly down against concrete absorbing rapid shot recoil as orange sparks stream left-to-right. 0.400s–0.667s: subtle push-in while she narrows her eyes back onto the red scope with smoldering barrel embers. 0.667s–0.800s: blinding orange-white muzzle fireball explodes across the left frame edge driving heavy recoil backward into her shoulder. 0.800s–2.800s: muzzle flare fades into drifting golden sparks; CHR-03's head recoils slightly back then decisively snaps straight forward onto the scope while dark ponytail strands whip and settle smoothly in sunset backlight.
```
