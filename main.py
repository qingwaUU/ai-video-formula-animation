#!/usr/bin/env python3
"""Best AI Video Formula for Animation - Milo the Orange Cat and the Rain Lantern.

Writes the formula to /output/entry.txt (UTF-8, 1-1000 chars).
"""

import os

ENTRY = """FORMULA: Milo the Orange Cat and the Rain Lantern - rerun tomorrow, same cat, sound, look.

CHARACTER LOCK: Milo=orange tabby, big green eyes, blue knitted scarf, seed 4177 fixed. Ref milo_ref.png in every prompt; add only the action.

SOUND LOCK: one voice each - Milo warm meow (ElevenLabs 'Milo-warm'). SFX rain -18dB. Music piano 72BPM, same loop. Mix: voice -12, rain -18, piano -24 dB.

QUALITY LOCK: 9:16, 1080p, 24fps, Pixar 3D, soft warm light. Slow push-in, 5s each, no fast pans.

WORKFLOW: 1 lock sheet, seed, ref. 2 prompt=[STYLE]+[MILO]+action+camera. 3 generate (Runway/Kling 2.1). 4 voice+SFX+music. 5 edit in CapCut, -14 LUFS. 6 QC scene 1 vs 3; mismatch=regenerate.

SCENES: S1 Milo walks alone in rain, lantern unlit, slow push-in. S2 lantern lights warm gold, rain turns to sparkles, hold. S3 Milo shares the light with friends under one umbrella, pull-back.

CARRY-OVER: each scene starts from the previous last frame + same seed, sheet, voice, music; only the action changes."""

def main():
    os.makedirs("/output", exist_ok=True)
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text.strip()) <= 1000, f"entry length {len(text.strip())} out of range"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text.strip())} chars)")

if __name__ == "__main__":
    main()
