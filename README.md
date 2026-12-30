<p align="center">
  <a href="https://cannux.ca/">
    <img src="https://cannux.ca/images/Tuque.svg" alt="Tuque, the Cannux mascot" width="96">
  </a>
</p>

<h1 align="center">cannux-artwork</h1>

<p align="center">
  Tuque and the Cannux look: logos, wallpapers, GRUB and Plymouth boot themes.<br>
  <a href="https://cannux.ca/">cannux.ca</a> ·
  <a href="https://github.com/cannux/cannux">Main repository</a> ·
  <a href="https://cannux.ca/fr/">Français</a>
</p>

> **Status: in use.** The `cannux-artwork` package provides the Cannux wallpaper, lock screen, login, GRUB and Plymouth themes and the boot-menu background of the Cannux test images.

## What it is

The visual identity of Cannux: Tuque the mascot, logos, wallpapers, and the GRUB and Plymouth boot themes. The package registers its artwork with `update-alternatives`, the same way Debian's `desktop-base` does, so nothing in the base system is overwritten.

Tuque is the Canadian cousin of Tux, the Linux penguin created by Larry Ewing (lewing@isc.tamu.edu) with The GIMP.

## Contents

This repository is the source of truth for Cannux artwork. Other repositories, such as the website in [`cannux/cannux`](https://github.com/cannux/cannux), use copies of these files.

| Path | What it is |
| --- | --- |
| `tuque/tuque.svg` | Tuque, full body: the main mascot artwork |
| `tuque/tuque-head.svg` | Tuque's head, for small sizes and icons |
| `web/favicon.svg` | Website favicon |
| `web/apple-touch-icon.png` | Icon for phones and tablets (180×180) |
| `branding/github/cannux-avatar.png` | GitHub organization avatar (1000×1000) |
| `branding/github/cannux-social-preview.png` | Repository social preview card (1280×640) |
| `branding/github/*.svg` | Editable sources for the GitHub images. Tuque is embedded, and the text uses the Inter font. Export with `rsvg-convert` or Inkscape. |
| `branding/cannux-circle.png`, `.svg` | The Cannux badge: Tuque in a ring reading "cannux.ca · Polite by default, secure by design" (3300×2550). The text in the SVG uses Arial Bold. |
| `branding/cannux-banner.jpg`, `.svg` | The Cannux banner: Tuque beside the CANNUX.CA wordmark (8000×2500) |
| `debian/` | Debian packaging for the `cannux-artwork` package |
| `plymouth/cannux/` | Plymouth boot theme source (script plugin) |
| `ascii/` | The maple leaf and the Cannux name as ASCII art for terminals: the `fastfetch` logo and the login banner (see `ascii/README.md`) |
| `branding/cannux-banner.svg` | The banner, also the source of the login screen's logo: `generate-artwork.py` makes "NUX" white for dark backgrounds and crops before ".CA" |
| `debian/generate-artwork.py` | Run by the package build: crops and scales the images in `art/` to every installed size, and renders the logos and emblems |
| `art/` | **The source images** for the wallpaper, lock screen, login, GRUB, Plymouth and boot menus, as PNG files (see below) |

To change the artwork, change it here first, then update the copies where it is used.

## Building the package

The `cannux-artwork` package registers its artwork with `update-alternatives`, the same way Debian's `desktop-base` does: the theme, wallpapers, login and GRUB backgrounds and the Plymouth theme become the `desktop-theme`, `desktop-background`, `desktop-login-background`, `desktop-grub` and `default.plymouth` alternatives, so nothing in the base system is overwritten.

Build with:

```
sudo apt install debhelper librsvg2-bin
dpkg-buildpackage -us -uc -b
```

## The look

- **Wallpaper and lock screen:** a northern night over a boreal treeline and a lake. The foreground tree is the current release's codename tree (decision 0003): a juniper for 0.1. Tuque sits, small, on the dock; the lock screen leaves him out.
- **Login, GRUB, Plymouth and boot menus:** dark, with a small maple leaf and the buffalo-plaid band from Tuque's shirt. The centre stays clear for menus and the login box.

### Changing the images

The package is built from the PNG images in `art/`. Redraw or replace any of them in your editor of choice, keeping the file names:

| Image | Used for |
| --- | --- |
| `wallpaper-*.png` | Desktop wallpaper |
| `lockscreen-*.png` | Lock screen |
| `plaid-*.png` | Login screen, GRUB and the boot menus of Cannux images |
| `plaid-plain-*.png` | Plymouth boot splash background (Tuque is added on top) and the login screen without logo |

Each comes in two shapes: `-16x9` (3840×2160) and `-4x3` (2880×2160). The build crops and scales the closer one to every size it installs, so:

- **Keep important things away from the edges**, so they survive cropping to other screen shapes.
- **Keep the centre clear** on the `plaid` images: menus and the login box sit there.
- **No text in the images**, or convert it to shapes first, so it looks the same everywhere.

## Using it

Install the `cannux-artwork` package (see "Building the package" above). The artwork is licensed under CC BY-SA 4.0. The Cannux name and Tuque are also covered by the project's trademark policy in the [main repository](https://github.com/cannux/cannux).

## Contributing

Contributions are welcome. Please read the [contributing guide](https://github.com/cannux/.github/blob/main/CONTRIBUTING.md) and the [security policy](https://github.com/cannux/.github/blob/main/SECURITY.md) and follow the [code of conduct](https://github.com/cannux/.github/blob/main/CODE_OF_CONDUCT.md). All commits must be signed.

## Licence

[Creative Commons Attribution-ShareAlike 4.0 International](LICENCE) (CC BY-SA 4.0)

---

<details>
<summary><strong>Français</strong></summary>

<br>

**cannux-artwork** : Tuque et l'identité visuelle de Cannux : logos, fonds d'écran, thèmes de démarrage GRUB et Plymouth.

> **État : débuts.** Les illustrations sources de Tuque, les icônes du site Web et les images GitHub sont ici. Le paquet Debian existe et enregistre des thèmes de démarrage et des fonds d'écran provisoires avec `update-alternatives`; les thèmes et fonds d'écran définitifs restent à concevoir.

#### Description

L'identité visuelle de Cannux : Tuque la mascotte, les logos, les fonds d'écran et les thèmes de démarrage GRUB et Plymouth. Le paquet enregistre ses illustrations avec `update-alternatives`, comme le fait `desktop-base` de Debian, afin que rien ne soit écrasé dans le système de base.

Tuque est le cousin canadien de Tux, le manchot de Linux créé par Larry Ewing (lewing@isc.tamu.edu) avec The GIMP.

#### Contenu

Ce dépôt est la source de référence des illustrations de Cannux. Les autres dépôts, comme le site Web dans [`cannux/cannux`](https://github.com/cannux/cannux), utilisent des copies de ces fichiers.

| Chemin | Description |
| --- | --- |
| `tuque/tuque.svg` | Tuque en entier : l'illustration principale de la mascotte |
| `tuque/tuque-head.svg` | La tête de Tuque, pour les petites tailles et les icônes |
| `web/favicon.svg` | Icône de favori du site Web |
| `web/apple-touch-icon.png` | Icône pour téléphones et tablettes (180×180) |
| `branding/github/cannux-avatar.png` | Avatar de l'organisation GitHub (1000×1000) |
| `branding/github/cannux-social-preview.png` | Carte d'aperçu pour les réseaux sociaux (1280×640) |
| `branding/github/*.svg` | Sources modifiables des images GitHub. Tuque y est intégré, et le texte utilise la police Inter. Exportez avec `rsvg-convert` ou Inkscape. |
| `branding/cannux-circle.png`, `.svg` | L'écusson de Cannux : Tuque dans un anneau portant « cannux.ca · Polite by default, secure by design » (3300×2550). Le texte du SVG utilise Arial Bold. |
| `branding/cannux-banner.jpg`, `.svg` | La bannière de Cannux : Tuque à côté du mot-symbole CANNUX.CA (8000×2500) |
| `debian/` | Empaquetage Debian du paquet `cannux-artwork` |
| `plymouth/cannux/` | Sources du thème de démarrage Plymouth (greffon script) |
| `art/` | Les images sources des fonds d'écran, de l'écran de verrouillage, de l'ouverture de session, de GRUB, de Plymouth et des menus de démarrage (PNG) |
| `ascii/` | La feuille d'érable et le nom Cannux en art ASCII pour les terminaux : logo de `fastfetch` et bannière d'ouverture de session |
| `branding/cannux-banner.svg` | La bannière, aussi la source du logo de l'écran de connexion : `generate-artwork.py` met « NUX » en blanc pour les fonds sombres et coupe avant « .CA » |
| `debian/generate-artwork.py` | Exécuté lors de la compilation du paquet : recadre et redimensionne les images de `art/` à chaque taille installée, et produit les logos et emblèmes |

Pour modifier les illustrations, modifiez-les d'abord ici, puis mettez à jour les copies là où elles sont utilisées.

#### Compiler le paquet

Le paquet `cannux-artwork` enregistre ses illustrations avec `update-alternatives`, comme le fait `desktop-base` de Debian : le thème, les fonds d'écran, les arrière-plans de connexion et de GRUB ainsi que le thème Plymouth deviennent les alternatives `desktop-theme`, `desktop-background`, `desktop-login-background`, `desktop-grub` et `default.plymouth`, de sorte que rien ne soit écrasé dans le système de base.

Pour compiler :

```
sudo apt install debhelper librsvg2-bin
dpkg-buildpackage -us -uc -b
```

Les thèmes et fonds d'écran installés par le paquet sont provisoires, dérivés de la mascotte Tuque; les illustrations définitives restent à concevoir.

#### Utilisation

Installez le paquet `cannux-artwork` (voir « Compiler le paquet » ci-dessus). Les illustrations sont sous licence CC BY-SA 4.0. Le nom Cannux et Tuque sont aussi visés par la politique sur les marques du projet, dans le [dépôt principal](https://github.com/cannux/cannux).

#### Contribuer

Les contributions sont les bienvenues. Veuillez lire le [guide de contribution](https://github.com/cannux/.github/blob/main/CONTRIBUTING.md) et la [politique de sécurité](https://github.com/cannux/.github/blob/main/SECURITY.md) et respecter le [code de conduite](https://github.com/cannux/.github/blob/main/CODE_OF_CONDUCT.md). Toutes les validations (commits) doivent être signées.

#### Licence

[Creative Commons Attribution - Partage dans les mêmes conditions 4.0 International](LICENCE) (CC BY-SA 4.0)

</details>

<p align="center"><sub>Part of <a href="https://cannux.ca/">Cannux</a>, a community-run sovereign Canadian Linux distribution · Not affiliated with the Government of Canada</sub></p>
