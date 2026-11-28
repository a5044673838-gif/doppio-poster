#!/usr/bin/env python3
"""Render the Doppio poster (1080x1350 PNG) entirely in code with PIL.

Creative: dark-plum "meeting at night" poster, a glowing coral sound-wave
ribbon flowing across it — a meeting switching languages mid-flow. Hook:
"Bangla, then English — mid-sentence. Doppio keeps up."
Logo drawn exactly per the official SVG geometry (dark-background colours).
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1350

CREAM = (243, 238, 233)      # #F3EEE9 (dark-bg substitute for #3B2C56)
CORAL = (240, 102, 74)       # #F0664A
PEACH = (244, 164, 126)      # #F4A47E
PLUM_TOP = (58, 35, 72)      # #3A2348
PLUM_BOT = (26, 15, 39)      # #1A0F27
MUTED = (203, 190, 205)

F_BOLD = os.path.join(HERE, "Outfit-Bold.ttf")
F_MED = os.path.join(HERE, "Outfit-Medium.ttf")
F_REG = os.path.join(HERE, "Outfit-Regular.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def main():
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    # vertical gradient
    for y in range(H):
        d.line([(0, y), (W, y)], fill=lerp(PLUM_TOP, PLUM_BOT, y / H))

    # soft glows (drawn on overlay, blurred)
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([760, -160, 1240, 320], fill=(240, 102, 74, 46))
    gd.ellipse([-220, 1080, 260, 1560], fill=(150, 90, 180, 40))
    gd.ellipse([300, 480, 900, 900], fill=(240, 102, 74, 18))
    glow = glow.filter(ImageFilter.GaussianBlur(90))
    img.paste(glow, (0, 0), glow)
    d = ImageDraw.Draw(img)

    # ---- official Doppio logo, per SVG geometry, dark-background colours ----
    # SVG viewBox 330x100; render at width 600 -> scale s
    s = 600 / 330.0
    ox, oy = (W - 600) / 2, 92
    c1 = (ox + 42 * s, oy + 46 * s)
    c2 = (ox + 62 * s, oy + 58 * s)
    d.ellipse([c1[0] - 26 * s, c1[1] - 26 * s, c1[0] + 26 * s, c1[1] + 26 * s],
              fill=CREAM)
    d.ellipse([c2[0] - 22 * s, c2[1] - 22 * s, c2[0] + 22 * s, c2[1] + 22 * s],
              fill=CORAL)
    # peach circle clipped to the cream circle
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.ellipse([c2[0] - 22 * s, c2[1] - 22 * s, c2[0] + 22 * s, c2[1] + 22 * s],
               fill=PEACH + (255,))
    mask = Image.new("L", (W, H), 0)
    md = ImageDraw.Draw(mask)
    md.ellipse([c1[0] - 26 * s, c1[1] - 26 * s, c1[0] + 26 * s, c1[1] + 26 * s],
               fill=255)
    # peach circle clipped to the cream circle: paste with a mask that is
    # the intersection of the clip circle and the peach layer's own alpha
    # (pasting an RGBA layer with only the clip mask would write the layer's
    # transparent black pixels into the cream circle).
    from PIL import ImageChops
    mask = ImageChops.multiply(mask, layer.split()[3])
    img.paste(layer, (0, 0), mask)
    d = ImageDraw.Draw(img)
    # logo wordmark: "Dop" cream + "p" coral + "io" cream, Outfit 700
    lf = font(F_BOLD, int(50 * s))
    tx, ty = ox + 100 * s, oy + 68 * s
    for piece, color in (("Dop", CREAM), ("p", CORAL), ("io", CREAM)):
        d.text((tx, ty), piece, font=lf, fill=color, anchor="ls")
        tx += d.textlength(piece, font=lf)
    logo_bottom = oy + 100 * s

    # tagline under logo
    tf = font(F_REG, 36)
    tag = "AI note taker for meetings, classes & calls"
    d.text((W / 2, logo_bottom + 42), tag, font=tf, fill=MUTED, anchor="ma")

    # ---- sound-wave ribbon ----
    wave = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    wd = ImageDraw.Draw(wave)
    for amp, phase, alpha, width in ((38, 0.0, 150, 4), (24, 1.4, 100, 3),
                                     (48, 2.6, 70, 3)):
        pts = []
        for x in range(0, W + 8, 8):
            y = 425 + amp * math.sin(x / 130.0 + phase)
            pts.append((x, y))
        wd.line(pts, fill=CORAL + (alpha,), width=width, joint="curve")
    img.paste(wave, (0, 0), wave)
    d = ImageDraw.Draw(img)

    # ---- headline ----
    hf = font(F_BOLD, 84)
    lines = [("Bangla, then English —", CREAM),
             ("mid-sentence.", PEACH),
             ("Doppio keeps up.", CREAM)]
    y = 495
    for text, color in lines:
        d.text((W / 2, y), text, font=hf, fill=color, anchor="ma")
        y += 98

    # ---- audio bars ----
    bars = [14, 26, 40, 30, 50, 64, 44, 70, 53, 33, 59, 46, 27, 38, 20]
    bw, gap = 14, 12
    total = len(bars) * bw + (len(bars) - 1) * gap
    bx = (W - total) / 2
    by = y + 46
    for i, bh in enumerate(bars):
        x0 = bx + i * (bw + gap)
        col = CORAL if i % 3 == 0 else PEACH
        d.rounded_rectangle([x0, by - bh / 2, x0 + bw, by + bh / 2],
                            radius=7, fill=col)
    y = by + 48

    # ---- bullet card (3 short factual bullets, one line each) ----
    card_x0, card_w = 60, W - 120
    card_y0 = y
    bullets = [
        "60+ languages — even mid-sentence switches",
        "No bot joins your meeting",
        "Audio never stored — transcribed live, then gone",
    ]
    bf = font(F_MED, 34)
    line_h = 52
    card_h = len(bullets) * line_h + 56
    card = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    cd = ImageDraw.Draw(card)
    cd.rounded_rectangle([card_x0, card_y0, card_x0 + card_w, card_y0 + card_h],
                         radius=28, fill=(255, 255, 255, 14),
                         outline=(243, 238, 233, 46), width=2)
    img.paste(card, (0, 0), card)
    d = ImageDraw.Draw(img)
    byy = card_y0 + 28
    for line in bullets:
        d.ellipse([card_x0 + 34, byy + 12, card_x0 + 48, byy + 26], fill=CORAL)
        d.text((card_x0 + 66, byy), line, font=bf, fill=CREAM, anchor="la")
        byy += line_h

    # one more fact, centred between card and CTA
    ff = font(F_REG, 32)
    d.text((W / 2, card_y0 + card_h + 34),
           "Summary + action items right after the meeting",
           font=ff, fill=MUTED, anchor="ma")

    # ---- CTA ----
    cta_y = card_y0 + card_h + 78
    cf = font(F_BOLD, 46)
    cta = "Try free: heydoppio.com"
    tw = d.textlength(cta, font=cf)
    pill_w = tw + 90
    px0 = (W - pill_w) / 2
    d.rounded_rectangle([px0, cta_y, px0 + pill_w, cta_y + 96], radius=48,
                        fill=CORAL)
    d.text((W / 2, cta_y + 48), cta, font=cf, fill=(26, 15, 39), anchor="mm")
    sf = font(F_REG, 32)
    d.text((W / 2, cta_y + 140), "Free · 2 hours a month · No card needed",
           font=sf, fill=MUTED, anchor="ma")

    out = os.path.join(HERE, "doppio-poster.png")
    img.save(out)
    print("saved", out, img.size)


if __name__ == "__main__":
    main()
