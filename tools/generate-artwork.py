#!/usr/bin/env python3
# Generate the Cannux artwork installed by the cannux-artwork package.
#
# The themes and wallpapers are placeholders: the final artwork still has
# to be designed (see cannux-artwork issue #1). Everything is assembled
# from the Tuque SVG sources in this repository, rendered with
# rsvg-convert at build time.
#
# Usage: generate-artwork.py <source-dir> <output-dir>
#
# The output directory is populated with the /usr/share tree the package
# installs.

import os
import shutil
import subprocess
import sys


WALLPAPER_SIZES = [
    (1280, 800),
    (1280, 1024),
    (1600, 1200),
    (1920, 1080),
    (1920, 1200),
    (2560, 1440),
    (2560, 1600),
    (3200, 1800),
    (3200, 2000),
    (3840, 2160),
    (5120, 2880),
]

# Cannux brand colours, from branding/github.
NAVY = "#15181B"
RED = "#C8102E"
OFFWHITE = "#F8F9F9"
SLATE = "#4F5A64"


def tuque_inner(srcdir):
    """Inner content of tuque.svg, for embedding in scene SVGs."""
    with open(os.path.join(srcdir, "tuque", "tuque.svg")) as f:
        data = f.read()
    start = data.index(">", data.index("<svg")) + 1
    end = data.index("</svg>")
    return data[start:end]


def tuque_head_inner(srcdir):
    """Inner content of tuque-head.svg, for embedding in scene SVGs."""
    with open(os.path.join(srcdir, "tuque", "tuque-head.svg")) as f:
        data = f.read()
    start = data.index(">", data.index("<svg")) + 1
    end = data.index("</svg>")
    return data[start:end]


def nested_svg(inner, viewbox, x, y, width, height):
    return (
        '<svg x="%s" y="%s" width="%s" height="%s" viewBox="%s">%s</svg>'
        % (x, y, width, height, viewbox, inner)
    )


def tuque_viewbox(srcdir):
    with open(os.path.join(srcdir, "tuque", "tuque.svg")) as f:
        data = f.read()
    tag = data[: data.index(">", data.index("<svg"))]
    vb = tag.split('viewBox="')[1].split('"')[0]
    return vb


def wallpaper_svg(srcdir, width, height, logo=True):
    """Placeholder wallpaper: deep navy gradient, a red band low on the
    canvas and Tuque standing at the right. Aspect ratios other than
    16:9 are produced by widening the viewBox."""
    inner = tuque_inner(srcdir)
    vb = tuque_viewbox(srcdir)
    vb_parts = [float(v) for v in vb.split()]
    vb_w, vb_h = vb_parts[2], vb_parts[3]

    mascot_h = height * 0.62
    mascot_w = mascot_h * vb_w / vb_h
    mascot_x = width - mascot_w - width * 0.07
    mascot_y = height - mascot_h - height * 0.06

    logo_markup = ""
    if logo:
        logo_markup = nested_svg(
            inner, vb, mascot_x, mascot_y, mascot_w, mascot_h
        )

    band_y = height * 0.88
    return """<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{slate}"/>
      <stop offset="0.55" stop-color="{navy}"/>
      <stop offset="1" stop-color="{navy}"/>
    </linearGradient>
    <radialGradient id="glow" cx="0.72" cy="0.28" r="0.75">
      <stop offset="0" stop-color="{offwhite}" stop-opacity="0.14"/>
      <stop offset="1" stop-color="{offwhite}" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect width="{w}" height="{h}" fill="url(#sky)"/>
  <rect width="{w}" height="{h}" fill="url(#glow)"/>
  <circle cx="{mx}" cy="{my}" r="{mr}" fill="{offwhite}" opacity="0.9"/>
  <rect x="0" y="{band_y}" width="{w}" height="{band_h}" fill="{red}" opacity="0.85"/>
  {logo}
</svg>
""".format(
        w=width,
        h=height,
        navy=NAVY,
        red=RED,
        slate=SLATE,
        offwhite=OFFWHITE,
        band_y=band_y,
        band_h=height - band_y,
        mx=width * 0.2,
        my=height * 0.18,
        mr=min(width, height) * 0.06,
        logo=logo_markup,
    )


def lockscreen_svg(srcdir, width, height):
    """Placeholder lockscreen: same scene, dimmer, no mascot."""
    inner = tuque_inner(srcdir)
    vb = tuque_viewbox(srcdir)
    vb_parts = [float(v) for v in vb.split()]
    vb_w, vb_h = vb_parts[2], vb_parts[3]

    mascot_h = height * 0.38
    mascot_w = mascot_h * vb_w / vb_h
    mascot_x = width / 2 - mascot_w / 2
    mascot_y = height - mascot_h - height * 0.08

    return """<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{navy}"/>
      <stop offset="1" stop-color="#000000"/>
    </linearGradient>
  </defs>
  <rect width="{w}" height="{h}" fill="url(#sky)"/>
  <rect x="0" y="{band_y}" width="{w}" height="{band_h}" fill="{red}" opacity="0.55"/>
  {logo}
</svg>
""".format(
        w=width,
        h=height,
        navy=NAVY,
        red=RED,
        band_y=height * 0.92,
        band_h=height * 0.08,
        logo=nested_svg(inner, vb, mascot_x, mascot_y, mascot_w, mascot_h),
    )


def login_svg(srcdir, width, height, logo=True):
    """Placeholder login background."""
    svg = wallpaper_svg(srcdir, width, height, logo=logo)
    return svg


def write(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(data)


def render(svg_path, png_path, width=None):
    os.makedirs(os.path.dirname(png_path), exist_ok=True)
    cmd = ["rsvg-convert", svg_path, "-o", png_path]
    if width:
        cmd += ["-w", str(width), "-a"]
    subprocess.run(cmd, check=True)


def gnome_background_xml(prefix, subdir, sizes):
    lines = [
        "<background>",
        "  <static>",
        "    <duration>8640000.0</duration>",
        "    <file>",
    ]
    for w, h in sizes:
        lines.append(
            '      <size width="%d" height="%d">%s/%s/contents/images/%dx%d.svg</size>'
            % (w, h, prefix, subdir, w, h)
        )
    lines += ["    </file>", "  </static>", "</background>", ""]
    return "\n".join(lines)


METADATA = """{
    "KPlugin": {
        "Name": "Cannux",
        "Id": "Cannux",
        "License": "CC-BY-SA-4.0",
        "Authors": [
            {
                "Name": "The Cannux project",
                "Email": "hello@cannux.ca"
            }
        ]
    }
}
"""


def main():
    srcdir, outdir = sys.argv[1], sys.argv[2]
    share = os.path.join(outdir, "usr/share")

    theme = os.path.join(share, "desktop-base/cannux-theme")
    theme_prefix = "/usr/share/desktop-base/cannux-theme"

    for subdir, scene in (
        ("wallpaper", wallpaper_svg),
        ("lockscreen", lockscreen_svg),
    ):
        for w, h in WALLPAPER_SIZES:
            write(
                os.path.join(
                    theme, subdir, "contents/images/%dx%d.svg" % (w, h)
                ),
                scene(srcdir, w, h),
            )
        write(
            os.path.join(theme, subdir, "gnome-background.xml"),
            gnome_background_xml(theme_prefix, subdir, WALLPAPER_SIZES),
        )
        write(os.path.join(theme, subdir, "metadata.json"), METADATA)

    for w, h in ((1920, 1080),):
        write(
            os.path.join(theme, "login/background.svg"),
            login_svg(srcdir, w, h, logo=True),
        )
        write(
            os.path.join(theme, "login/background-nologo.svg"),
            login_svg(srcdir, w, h, logo=False),
        )

    # GRUB backgrounds: the same scene, rendered as PNG at the two
    # aspect ratios update-alternatives distinguishes.
    grub_dir = os.path.join(theme, "grub")
    os.makedirs(grub_dir, exist_ok=True)
    for name, (w, h) in (("4x3", (1600, 1200)), ("16x9", (1920, 1080))):
        svg_path = os.path.join(grub_dir, "grub-%s.svg" % name)
        png_path = os.path.join(grub_dir, "grub-%s.png" % name)
        write(svg_path, wallpaper_svg(srcdir, w, h))
        render(svg_path, png_path, width=w)
        os.remove(svg_path)
    write(
        os.path.join(grub_dir, "grub_background.sh"),
        "WALLPAPER=/usr/share/images/desktop-base/desktop-grub.png\n"
        "COLOR_NORMAL=white/black\n"
        "COLOR_HIGHLIGHT=black/white\n",
    )

    # Vendor logos: Tuque as the Cannux logo.
    logos_dir = os.path.join(share, "desktop-base/cannux-logos")
    os.makedirs(logos_dir, exist_ok=True)
    shutil.copy(
        os.path.join(srcdir, "tuque/tuque-head.svg"),
        os.path.join(logos_dir, "logo.svg"),
    )
    for size in (64, 128, 256):
        render(
            os.path.join(logos_dir, "logo.svg"),
            os.path.join(logos_dir, "logo-%d.png" % size),
            width=size,
        )

    # Vendor emblems, same layout as desktop-base's icons.
    for size in (64, 128, 256):
        render(
            os.path.join(logos_dir, "logo.svg"),
            os.path.join(
                share,
                "icons/cannux/%dx%d/emblems/emblem-cannux.png" % (size, size),
            ),
            width=size,
        )
    head = os.path.join(srcdir, "tuque", "tuque-head.svg")
    write(
        os.path.join(
            share, "icons/cannux/scalable/emblems/emblem-cannux.svg"
        ),
        open(head).read(),
    )
    # Monochrome variants: recolour the head artwork. Placeholders
    # until the real emblems are designed.
    head_data = open(head).read()
    import re

    white = re.sub(r'rgb\([^)]*\)|#[0-9a-fA-F]{6}|black', "#FFFFFF", head_data)
    write(
        os.path.join(
            share, "icons/cannux/scalable/emblems/emblem-cannux-white.svg"
        ),
        white,
    )
    symbolic = re.sub(
        r'rgb\([^)]*\)|#[0-9a-fA-F]{6}|black', "#15181B", head_data
    )
    write(
        os.path.join(
            share, "icons/cannux/scalable/emblems/emblem-cannux-symbolic.svg"
        ),
        symbolic,
    )
    for variant in ("white", "symbolic"):
        svg_path = os.path.join(
            share,
            "icons/cannux/scalable/emblems/emblem-cannux-%s.svg" % variant,
        )
        for size in (64, 128, 256):
            render(
                svg_path,
                os.path.join(
                    share,
                    "icons/cannux/%dx%d/emblems/emblem-cannux-%s.png"
                    % (size, size, variant),
                ),
                width=size,
            )

    # Directories the maintainer scripts write links into. desktop-base
    # normally provides them, but nothing in its postinst creates them,
    # and this package must not depend on installation order.
    for d in (
        "images",
        "images/desktop-base",
        "icons/vendor/64x64/emblems",
        "icons/vendor/128x128/emblems",
        "icons/vendor/256x256/emblems",
        "icons/vendor/scalable/emblems",
    ):
        os.makedirs(os.path.join(share, d), exist_ok=True)

    # Direct Plasma wallpaper link, as desktop-base ships per theme.
    wallpapers_dir = os.path.join(share, "wallpapers")
    os.makedirs(wallpapers_dir, exist_ok=True)
    link = os.path.join(wallpapers_dir, "Cannux")
    if os.path.lexists(link):
        os.remove(link)
    os.symlink("../desktop-base/cannux-theme/wallpaper", link)

    # Plymouth theme: copy the script files and render the images.
    ply_src = os.path.join(srcdir, "plymouth/cannux")
    ply_dir = os.path.join(share, "plymouth/themes/cannux")
    os.makedirs(ply_dir, exist_ok=True)
    for name in ("cannux.plymouth", "cannux.script"):
        shutil.copy(os.path.join(ply_src, name), os.path.join(ply_dir, name))

    bg_svg = os.path.join(ply_dir, "background.svg")
    write(bg_svg, lockscreen_svg(srcdir, 1920, 1080))
    render(bg_svg, os.path.join(ply_dir, "background.png"))
    os.remove(bg_svg)

    logo_svg = os.path.join(ply_dir, "logo.svg")
    write(logo_svg, open(head).read())
    render(logo_svg, os.path.join(ply_dir, "logo.png"), width=256)
    os.remove(logo_svg)

    # Spinner frames: a red maple-red arc rotating around a ring.
    for i in range(36):
        angle = i * 10
        frame_svg = os.path.join(ply_dir, "spinner.svg")
        write(
            frame_svg,
            """<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64">
  <g transform="rotate({angle} 32 32)">
    <circle cx="32" cy="8" r="6" fill="{red}"/>
  </g>
  <circle cx="32" cy="32" r="22" fill="none" stroke="{offwhite}" stroke-opacity="0.25" stroke-width="3"/>
</svg>
""".format(angle=angle, red=RED, offwhite=OFFWHITE),
        )
        render(
            frame_svg,
            os.path.join(ply_dir, "spinner-%02d.png" % i),
        )
        os.remove(frame_svg)


if __name__ == "__main__":
    main()
