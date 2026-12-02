#!/usr/bin/env python3
"""Genera un vídeo promocional vertical (1080x1920) a partir de las fotos de sofás.

Uso: python3 make_video.py salida.mp4 foto1.jpg foto2.jpg ...
"""
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, FPS = 1080, 1920, 30
GOLD = (212, 175, 55)
WHITE = (255, 255, 255)
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

INTRO, PHOTO, OUTRO, FADE = 3.5, 3.5, 4.5, 0.5
CAPTIONS = [
    "Sofás chaise longue a medida",
    "Cabezales y asientos reclinables",
    "Máximo confort para tu hogar",
    "Calidad que se nota",
]


def font(path, size):
    return ImageFont.truetype(path, size)


def ease(x):
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)


def cover(img, w, h):
    s = max(w / img.width, h / img.height)
    img = img.resize((int(img.width * s + 0.5), int(img.height * s + 0.5)), Image.LANCZOS)
    l, t = (img.width - w) // 2, (img.height - h) // 2
    return img.crop((l, t, l + w, t + h))


def blurred_bg(img):
    bg = cover(img, W, H).filter(ImageFilter.GaussianBlur(40))
    dark = Image.new("RGB", (W, H), (20, 16, 14))
    return Image.blend(bg, dark, 0.55)


def draw_centered(draw, y, text, fnt, fill, alpha=1.0, shadow=True):
    a = int(255 * alpha)
    tw = draw.textlength(text, font=fnt)
    x = (W - tw) / 2
    if shadow:
        draw.text((x + 4, y + 4), text, font=fnt, fill=(0, 0, 0, int(a * 0.6)))
    draw.text((x, y), text, font=fnt, fill=fill + (a,))


def badge_layer(alpha, scale=1.0, y=380):
    """Texto principal: Nº1 EN GRANADA / Tapicería y Descanso."""
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    big = font(FONT_SERIF, int(230 * scale))
    mid = font(FONT_BOLD, int(78 * scale))
    sub = font(FONT_SERIF, int(70 * scale))
    draw_centered(d, y, "Nº1", big, GOLD, alpha)
    y2 = y + int(260 * scale)
    draw_centered(d, y2, "EN GRANADA", mid, WHITE, alpha)
    ly = y2 + int(115 * scale)
    lw = int(520 * scale)
    d.rectangle([(W - lw) // 2, ly, (W + lw) // 2, ly + 5], fill=GOLD + (int(255 * alpha),))
    draw_centered(d, ly + int(35 * scale), "Tapicería y Descanso", sub, WHITE, alpha)
    return layer


class Scene:
    def __init__(self, dur):
        self.dur = dur

    def frame(self, t):
        raise NotImplementedError


class Intro(Scene):
    def __init__(self, img):
        super().__init__(INTRO)
        self.bg = blurred_bg(img)

    def frame(self, t):
        p = t / self.dur
        z = 1.0 + 0.06 * p
        bg = self.bg.resize((int(W * z), int(H * z)), Image.BILINEAR)
        l, tp = (bg.width - W) // 2, (bg.height - H) // 2
        out = bg.crop((l, tp, l + W, tp + H)).convert("RGBA")
        a = ease(t / 0.9)
        out.alpha_composite(badge_layer(a, scale=0.9 + 0.1 * a, y=560))
        d = ImageDraw.Draw(out)
        draw_centered(d, 1380, "Sofás · Tapizados · Descanso", font(FONT_REG, 48), WHITE, ease((t - 1.0) / 0.8))
        return out.convert("RGB")


class Photo(Scene):
    def __init__(self, img, caption, idx):
        super().__init__(PHOTO)
        self.bg = blurred_bg(img)
        fw = W - 80
        fh = int(img.height * fw / img.width)
        self.photo = img.resize((int(fw * 1.12), int(fh * 1.12)), Image.LANCZOS)
        self.fw, self.fh = fw, fh
        self.caption = caption
        self.dir = 1 if idx % 2 == 0 else -1

    def frame(self, t):
        p = t / self.dur
        out = self.bg.copy().convert("RGBA")
        # Ken Burns: zoom suave + paneo horizontal dentro del marco
        cw = int(self.photo.width / (1.0 + 0.12 * p))
        ch = int(cw * self.fh / self.fw)
        maxx = self.photo.width - cw
        cx = int(maxx * (0.5 + 0.4 * self.dir * (p - 0.5)))
        cy = (self.photo.height - ch) // 2
        crop = self.photo.crop((cx, cy, cx + cw, cy + ch)).resize((self.fw, self.fh), Image.BILINEAR)
        py = (H - self.fh) // 2 + 40
        px = 40
        # marco dorado + sombra
        frame = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        fd = ImageDraw.Draw(frame)
        fd.rectangle([px - 8 + 12, py - 8 + 16, px + self.fw + 8 + 12, py + self.fh + 8 + 16], fill=(0, 0, 0, 120))
        frame = frame.filter(ImageFilter.GaussianBlur(14))
        out.alpha_composite(frame)
        d = ImageDraw.Draw(out)
        d.rectangle([px - 6, py - 6, px + self.fw + 5, py + self.fh + 5], fill=GOLD)
        out.paste(crop, (px, py))
        # cabecera fija
        top = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        td = ImageDraw.Draw(top)
        draw_centered(td, 230, "Nº1 EN GRANADA", font(FONT_SERIF, 92), GOLD)
        draw_centered(td, 350, "en Tapicería y Descanso", font(FONT_BOLD, 52), WHITE)
        out.alpha_composite(top)
        # rótulo inferior que entra deslizando
        a = ease((t - 0.3) / 0.6)
        cap = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        cd = ImageDraw.Draw(cap)
        cf = font(FONT_BOLD, 56)
        tw = cd.textlength(self.caption, font=cf)
        by = py + self.fh + 90 + int(40 * (1 - a))
        bw = tw + 90
        cd.rounded_rectangle([(W - bw) / 2, by, (W + bw) / 2, by + 110], radius=55, fill=GOLD + (int(235 * a),))
        cd.text(((W - tw) / 2, by + 22), self.caption, font=cf, fill=(30, 24, 20, int(255 * a)))
        out.alpha_composite(cap)
        return out.convert("RGB")


class Outro(Scene):
    def __init__(self, img):
        super().__init__(OUTRO)
        self.bg = blurred_bg(img)

    def frame(self, t):
        out = self.bg.copy().convert("RGBA")
        d = ImageDraw.Draw(out)
        draw_centered(d, 330, "Somos el", font(FONT_SERIF, 80), WHITE, ease(t / 0.6))
        pulse = 1.0 + 0.03 * np.sin(t * 4)
        out.alpha_composite(badge_layer(ease((t - 0.3) / 0.7), scale=pulse, y=470))
        d = ImageDraw.Draw(out)
        a = ease((t - 1.3) / 0.7)
        draw_centered(d, 1250, "Calidad, confort y diseño", font(FONT_REG, 54), WHITE, a)
        draw_centered(d, 1330, "para tu hogar", font(FONT_REG, 54), WHITE, a)
        a2 = ease((t - 2.0) / 0.7)
        cf = font(FONT_BOLD, 64)
        txt = "¡Ven a visitarnos!"
        tw = d.textlength(txt, font=cf)
        bw = tw + 110
        d.rounded_rectangle([(W - bw) / 2, 1500, (W + bw) / 2, 1630], radius=65, fill=GOLD + (int(255 * a2),))
        d.text(((W - tw) / 2, 1527), txt, font=cf, fill=(30, 24, 20, int(255 * a2)))
        return out.convert("RGB")


def main():
    outfile, paths = sys.argv[1], sys.argv[2:]
    imgs = [Image.open(p).convert("RGB") for p in paths]
    scenes = [Intro(imgs[0])]
    scenes += [Photo(im, CAPTIONS[i % len(CAPTIONS)], i) for i, im in enumerate(imgs)]
    scenes.append(Outro(imgs[-1]))

    # línea temporal con fundidos cruzados
    starts, t = [], 0.0
    for s in scenes:
        starts.append(t)
        t += s.dur - FADE
    total = t + FADE
    nframes = int(total * FPS)

    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error",
         "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
         "-f", "lavfi", "-t", f"{total:.3f}", "-i", "anullsrc=r=44100:cl=stereo",
         "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-shortest", "-movflags", "+faststart", outfile],
        stdin=subprocess.PIPE)
    for f in range(nframes):
        t = f / FPS
        active = [(i, t - starts[i]) for i, s in enumerate(scenes) if 0 <= t - starts[i] < s.dur]
        i, lt = active[0]
        img = scenes[i].frame(lt)
        if len(active) > 1:
            j, lt2 = active[1]
            img = Image.blend(img, scenes[j].frame(lt2), ease(lt2 / FADE))
        # fundido desde/hacia negro
        k = min(1.0, t / 0.4, (total - t) / 0.6)
        if k < 1.0:
            img = Image.blend(Image.new("RGB", (W, H)), img, max(0.0, k))
        ff.stdin.write(img.tobytes())
    ff.stdin.close()
    sys.exit(ff.wait())


if __name__ == "__main__":
    main()
