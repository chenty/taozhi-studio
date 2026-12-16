# Video Generation Unit `G2` (`EN` · Shots `#05–#08`)

| Unit | Film Shots | Global Window | Local Window | HappyWan Target | Entry → Exit Handoff |
| :---: | :--- | :--- | :--- | :--- | :--- |
| `G2` | `#05–#08` | `3.533–9.067s` | `0.000–5.534s` | `6s` (`720p`, `16:9`, trim to `5.534s`) | Hard cut in from `G1` → exits on `G2` Shot `#08` rapidly tilting upward along vertical blue beam for `G3` cloud-ascension match cut. |

## ASSET BINDINGS
- `@Image1` = `[Shot #05 | CHR-01 Silver-Haired Sniper Girl]` (`99_renders/keyframes/shot_005.png` — Verified)
- `@Image2` = `[Shot #06 | LOC-01 Raven & Blue Beam over Pylons]` (`99_renders/keyframes/shot_006.png`)
- `@Image3` = `[Shot #07 | CHR-04a Floaty Wuxia Swordsman Counter-Example]` (`99_renders/keyframes/shot_007.png` — Verified)
- `@Image4` = `[Shot #08 | LOC-01 Vertical Blue Beam on Railway]` (`99_renders/keyframes/shot_008.png`)

## Prompt

```text
## [GLOBAL]
Generation unit G2, local 0.000s–5.534s, covering film shots #05–#08. Hard cuts between shots; transition smoothly at the tail of #08 into upward velocity:
- STYLE & RENDER: Borderless high-detail 3D CG anime-cinematic render, crisp wind-blown hair simulation, harsh backlight contrast, atmospheric mist.
- ASSET BINDINGS: @Image1 [Shot #05], @Image2 [Shot #06], @Image3 [Shot #07], @Image4 [Shot #08].
- PACING RHYTHM: 0.000s–2.300s (#05) / 2.300s–3.034s (#06) / 3.034s–4.934s (#07) / 4.934s–5.534s (#08).
- PROP STATE: @Image1 sniper rifle stays locked on bipod against CHR-01 cheek; @Image3 golden sword remains extended in white swordsman's hand.
- ACTING & BEHAVIOR: At #05, CHR-01 squints her right eye calmly into the sniper scope with clenched jaw while gale-force wind whips her silver hair; hands never wobble. At #07, deliberately depict floaty, ungrounded footwork as a visual counter-example.
- VFX & PHYSICS FORMULA (1.mp4 Dual-Engine): Reinforce Contact Dynamics and environmental feedback—all motion obeys physical causality; contact points produce momentum transfer, reaction force, inertial feedback (recoil, knockback, impact micro-pause), and secondary motion (hair, cloth folds, water splash, debris, ground cracks) matching force vector, mass, velocity, and material properties. Enforce Lighting Interaction consistency—light sources dynamically drive real-time direct illumination, dynamic shadows, specular material reflections, and color spill with temporal consistency and spatial continuity synchronized to subject motion.
- AI-VFX-PROMPTER ENHANCEMENT (Cat 1 Emissive Beam + Cat 4 Wind Mist): 60/30/10 high-contrast lighting. At #05, dust motes and wind-sheared fog streaks race along backlight vector while optical lens flare kisses scope glass; at #06, fading cyan beam leaves swirling residual ionization sparks and ribbon trails behind raven wings; at #08, vertical cyan-white core beam emits intense upward curl-noise energy vortex and radial dust wake along tracks.
- SOUND & SCREEN TEXT: Whipping wind, wing flaps, ethereal beam hum. Zero screen text.

[Shot 1] (0.000s–2.300s) Reference @Image1: 29° medium close-up 4.5 meters out slowly tracking left as wind gusts blow silver hair leftward across CHR-01's cheek while her hands and rifle remain rock-steady locked onto the scope in bright white backlight.
[Shot 2] At 02.300s, hard cut to @Image2: 84° low-angle wide shot 12 meters away looking up at grey skies and power pylons as a glowing cyan beam fades out and a large black raven flaps swiftly toward screen-right.
[Shot 3] At 03.034s, hard cut to @Image3: 47° medium-wide pull-back 5 meters out on the cloudtop stone bridge; the white-armored swordsman drifts backward with noticeably weightless, ungrounded footsteps against swirling dark-crimson smoke.
[Shot 4] At 04.934s, hard cut to @Image4: 84° symmetrical wide shot 15 meters down the misty tracks as a vertical cyan-white energy pillar erupts skyward; the camera tilts rapidly straight up along the ascending light column into motion-blurred grey clouds.
```
