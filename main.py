"""Write the character-lock AI video formula to /output/entry.txt."""

from pathlib import Path

ENTRY = """CHARACTER LOCK, reuse verbatim
1 SHEET:original hero,5 views(front,3/4,side,back,6 expressions);anchors:face/eyes,hair+hex,outfit,4 palette hexes,proportions,signature prop.Save HERO_REF;never regenerate.
2 SHOT:'[anchors],[one action/pose],[lens/angle/move],[light+temp],[line/shading/fps]|Negative:extra fingers,hair/outfit change,face morph,text,watermark.'3-5s/shot.
3 CONTINUITY:same seed family;HERO_REF weight .8-1(LoRA/adapter+trigger if supported);lock wardrobe/prop/background/scene;start from prior last frame;match eyeline,direction,prop hand.
4 VOICE:one cloned/TTS profile(pitch,150wpm,accent,emotion);record dialogue first,animate to it;<=12 words/5s,.3s pauses,viseme lip-sync.Ambience -24dB,music -18dB ducked,SFX on visible hits,-14 LUFS.
5 FINISH:pass/fail face/hair/outfit/palette/prop;inpaint,deflicker,stabilize,24fps,2x upscale last;1080x1920/1920x1080 H.264 16Mbps.
FIX drift:raise ref,shorten;flicker:same seed+deflicker;lips:re-time,cut words;mushy:clean before upscale."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY.strip() and ENTRY == ENTRY.strip()
    assert ENTRY.count("\n") == 6  # title + 5 numbered steps + FIX line
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY, encoding="utf-8")
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(f"\n[{len(ENTRY)} characters -> {out}]")


if __name__ == "__main__":
    main()
