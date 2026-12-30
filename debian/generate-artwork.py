#!/usr/bin/env python3
# Generate the Cannux artwork installed by the cannux-artwork package.
#
# The wallpaper, lock screen, login, GRUB, Plymouth and boot-menu images come
# from the PNG images in art/, which can be redrawn in any editor. Each comes in
# a 16:9 and a 4:3 version; this script crops and scales the closer one to every
# size the package installs. Logos and emblems come from the Tuque SVGs, and
# the ASCII art in ascii/ is installed as it is.
#
# Usage: generate-artwork.py <source-dir> <output-dir>
#
# The output directory is populated with the /usr/share tree the package
# installs.

import base64
import os
import shutil
import subprocess
import sys


# One size per common screen shape; desktops scale to the exact screen.
WALLPAPER_SIZES = [
    (1280, 1024),
    (1600, 1200),
    (1920, 1080),
    (2560, 1600),
    (3840, 2160),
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


def art_source(srcdir, name, width, height):
    """art/<name>-16x9.png or art/<name>-4x3.png, whichever is closer to the target shape."""
    aspect = width / height
    best = min(("16x9", 16 / 9), ("4x3", 4 / 3), key=lambda a: abs(a[1] - aspect))[0]
    return os.path.join(srcdir, "art", "%s-%s.png" % (name, best))


def png_data_uri(path):
    with open(path, "rb") as f:
        return "data:image/png;base64," + base64.b64encode(f.read()).decode("ascii")


def cover_svg(png_path, width, height):
    """An SVG that fills width x height with the image, cropping its edges if the shapes differ."""
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">'
            '<image href="%s" x="0" y="0" width="%d" height="%d" preserveAspectRatio="xMidYMid slice"/>'
            "</svg>\n" % (width, height, width, height, png_data_uri(png_path), width, height)
            )


def fit(srcdir, name, width, height, out_png):
    """Render art/<name> to out_png at exactly width x height."""
    tmp = out_png + ".svg"
    write(tmp, cover_svg(art_source(srcdir, name, width, height), width, height))
    render(tmp, out_png, width=width)
    os.remove(tmp)


def write(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(data)


def render(svg_path, png_path, width=None, height=None):
    os.makedirs(os.path.dirname(png_path), exist_ok=True)
    cmd = ["rsvg-convert", svg_path, "-o", png_path]
    if width:
        cmd += ["-w", str(width), "-a"]
    if height:
        cmd += ["-h", str(height), "-a"]
    subprocess.run(cmd, check=True)


def wordmark_svg(srcdir):
    """Tuque and "CANNUX", from the banner, for dark backgrounds such as the login screen: the
    black "NUX" becomes white, and the view is cropped before ".CA"."""
    svg = open(os.path.join(srcdir, "branding/cannux-banner.svg")).read()
    svg = svg.replace("fill:rgb(6,0,0)", "fill:white")
    svg = svg.replace('width="100%" height="100%" viewBox="0 0 14028 4384"',
                      'viewBox="1120 1100 9080 2340"', 1)
    if 'viewBox="1120 1100 9080 2340"' not in svg:
        sys.exit("generate-artwork: branding/cannux-banner.svg changed; update wordmark_svg()")
    return svg


def gnome_background_xml(prefix, subdir, sizes):
    lines = [
        "<background>",
        "  <static>",
        "    <duration>8640000.0</duration>",
        "    <file>",
    ]
    for w, h in sizes:
        lines.append(
            '      <size width="%d" height="%d">%s/%s/contents/images/%dx%d.png</size>'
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

    for subdir in ("wallpaper", "lockscreen"):
        for w, h in WALLPAPER_SIZES:
            fit(srcdir, subdir, w, h,
                os.path.join(theme, subdir, "contents/images/%dx%d.png" % (w, h)))
        write(
            os.path.join(theme, subdir, "gnome-background.xml"),
            gnome_background_xml(theme_prefix, subdir, WALLPAPER_SIZES),
        )
        write(os.path.join(theme, subdir, "metadata.json"), METADATA)

    # Login backgrounds stay SVG files (desktop-base's alternative expects that), each
    # holding the image at 1920x1080.
    for name, art_name in (("background.svg", "plaid"), ("background-nologo.svg", "plaid-plain")):
        png = os.path.join(theme, "login", name + ".png")
        fit(srcdir, art_name, 1920, 1080, png)
        write(os.path.join(theme, "login", name), cover_svg(png, 1920, 1080))
        os.remove(png)

    # GRUB backgrounds: the same scene, rendered as PNG at the two
    # aspect ratios update-alternatives distinguishes.
    grub_dir = os.path.join(theme, "grub")
    os.makedirs(grub_dir, exist_ok=True)
    for name, (w, h) in (("4x3", (1600, 1200)), ("16x9", (1920, 1080))):
        fit(srcdir, "plaid", w, h, os.path.join(grub_dir, "grub-%s.png" % name))
    # Boot menus of the Cannux live and installer images (BIOS and UEFI), in both
    # shapes; cannux-live scales the closer one to each boot loader's size.
    for name, (w, h) in (("16x9", (1920, 1080)), ("4x3", (1600, 1200))):
        fit(srcdir, "plaid", w, h, os.path.join(theme, "boot", "background-%s.png" % name))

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
    # Logos with the name, which the login screen shows (GDM uses logo-text-version-64.png): the
    # same as Debian's set, at the same heights. Cannux's has no version number.
    for name in ("logo-text", "logo-text-version"):
        write(os.path.join(logos_dir, name + ".svg"), wordmark_svg(srcdir))
        for size in (64, 128, 256):
            render(os.path.join(logos_dir, name + ".svg"),
                   os.path.join(logos_dir, "%s-%d.png" % (name, size)), height=size)

    # Tuque as an account picture, in the list GNOME's Settings offers (Users, Picture). The
    # installer gives it to the accounts it creates.
    render(os.path.join(srcdir, "tuque/tuque-head.svg"),
           os.path.join(share, "pixmaps/faces/cannux-tuque.png"), width=256)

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

    # ASCII art for terminals (see ascii/README.md).
    ascii_dir = os.path.join(share, "cannux/ascii")
    os.makedirs(ascii_dir, exist_ok=True)
    for name in sorted(os.listdir(os.path.join(srcdir, "ascii"))):
        if name.endswith(".txt"):
            shutil.copy(os.path.join(srcdir, "ascii", name), os.path.join(ascii_dir, name))

    # Plymouth theme: copy the script files and render the images.
    ply_src = os.path.join(srcdir, "plymouth/cannux")
    ply_dir = os.path.join(share, "plymouth/themes/cannux")
    os.makedirs(ply_dir, exist_ok=True)
    for name in ("cannux.plymouth", "cannux.script"):
        shutil.copy(os.path.join(ply_src, name), os.path.join(ply_dir, name))

    fit(srcdir, "plaid-plain", 1920, 1080, os.path.join(ply_dir, "background.png"))

    # Tuque in full, rendered large enough to stay sharp on a 4K screen at the size cannux.script
    # draws him (a third of the screen's height).
    logo_svg = os.path.join(ply_dir, "logo.svg")
    write(logo_svg, open(os.path.join(srcdir, "tuque", "tuque.svg")).read())
    render(logo_svg, os.path.join(ply_dir, "logo.png"), width=720)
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

    # The passphrase entry box and its dots (see cannux.script), drawn at twice the size they
    # appear on a 1080p screen, so they stay sharp when scaled.
    entry_svg = os.path.join(ply_dir, "entry.svg")
    write(entry_svg, """<svg xmlns="http://www.w3.org/2000/svg" width="960" height="120" viewBox="0 0 960 120">
  <rect x="2" y="2" width="956" height="116" rx="20" fill="#1c1e20" fill-opacity="0.92"
        stroke="{offwhite}" stroke-opacity="0.8" stroke-width="4"/>
</svg>
""".format(offwhite=OFFWHITE))
    render(entry_svg, os.path.join(ply_dir, "entry.png"))
    os.remove(entry_svg)
    bullet_svg = os.path.join(ply_dir, "bullet.svg")
    write(bullet_svg, """<svg xmlns="http://www.w3.org/2000/svg" width="32" height="32" viewBox="0 0 32 32">
  <circle cx="16" cy="16" r="14" fill="{offwhite}"/>
</svg>
""".format(offwhite=OFFWHITE))
    render(bullet_svg, os.path.join(ply_dir, "bullet.png"))
    os.remove(bullet_svg)


if __name__ == "__main__":
    main()
