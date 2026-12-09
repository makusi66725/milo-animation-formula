#!/usr/bin/env python3
"""MILO LOCK v1: writes the scene-locked Milo animation formula to /output/entry.txt.

The formula is the entry: a verbatim character lock, a sound lock, a tool
chain with settings, and a six-scene application for Milo the Orange Cat and
the Rain Lantern, kept under the 1000-character gate.
"""

import os

FORMULA_LINES = (
    'MILO LOCK v1 — paste verbatim atop every scene prompt.',
    'CAT: Milo, small ginger tabby, torn left ear, faded red scarf, amber eyes, cream belly; 3/4 view, eye level.',
    "LANTERN: round paper lantern, warm 2700K glow, carried by its handle in Milo's mouth.",
    'LOOK: teal-blue rainy night, wet cobblestones; 24fps, 16:9, seed 7701, CFG 7; slow push-in, eye-level tracking.',
    'SOUND: rain -18 LUFS + 60Hz lantern hum -30dB; one C5 music-box note per cut; no other music.',
    'FLOW: character sheet (Midjourney v7) → first-frame lock → last-frame chains to next scene; Runway Gen-4 or Kling 2.1 motion; 5s/scene; QC each scene for drift (ear, scarf, eyes, glow, rain); Topaz upscale; DaVinci grade, teal shadows/warm highlights.',
    'SCENES: 1 Rainy street, Milo shakes off water. 2 Alley puddle, lantern reflection. 3 Lantern-shop window, Milo peers in, nose to glass. 4 Milo carries the lantern through rain. 5 Lantern glow spreads, rain turns gold down the street. 6 Dawn, rain stops, lantern dims, Milo curls up asleep.',
)
FORMULA = "\n".join(FORMULA_LINES)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(FORMULA)
    print("wrote /output/entry.txt (%d chars)" % len(FORMULA))


if __name__ == "__main__":
    main()
