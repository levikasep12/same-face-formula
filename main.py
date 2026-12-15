"""A reusable AI image formula that locks face, style, and light."""

from pathlib import Path

LIMIT = 1000
TEXT = """SAME-FACE FORMULA
Character lock: Mara, 34, oval face, straight black bob with a left part,
small mole under her left eye, amber eyes, faint smile lines.
Style lock: warm editorial photo, 85mm lens, shallow depth of field,
muted teal-and-amber palette, fine film grain, no text, no watermark.
Light lock: soft window light from camera-left, golden-hour warmth,
gentle shadows, catchlights in both eyes.
Template: [character lock] + [style lock] + [light lock] + {scene} +
{outfit} + {expression}, same reference image and seed every time;
change only scene, outfit and expression.
Scenes: 1) Mara in a rainy bookshop, green coat, reading.
2) Mara on a rooftop garden, linen shirt, laughing at the camera.
3) Mara in a night train, navy blazer, looking out the window.
Checklist: mole present? bob and part unchanged? amber eyes? light
still from camera-left? palette still teal-and-amber? grain, no text?
If any answer is no, regenerate; never fix drift by adding new traits."""


def main() -> None:
    assert 1 <= len(TEXT) <= LIMIT, len(TEXT)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
