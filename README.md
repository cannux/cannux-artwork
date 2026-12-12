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

> **Status: early.** The source artwork for Tuque, the website icons and the GitHub images is here. Boot themes, wallpapers and the Debian package are still to come.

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

To change the artwork, change it here first, then update the copies where it is used.

## Using it

Planned for Phase 6. The artwork is licensed under CC BY-SA 4.0. The Cannux name and Tuque are also covered by the project's trademark policy in the [main repository](https://github.com/cannux/cannux).

## Contributing

Contributions are welcome. Please read the [contributing guide](https://github.com/cannux/.github/blob/main/CONTRIBUTING.md) and the [security policy](https://github.com/cannux/.github/blob/main/SECURITY.md) and follow the [code of conduct](https://github.com/cannux/.github/blob/main/CODE_OF_CONDUCT.md). All commits must be signed.

## Licence

[Creative Commons Attribution-ShareAlike 4.0 International](LICENCE) (CC BY-SA 4.0)

---

<details>
<summary><strong>Français</strong></summary>

<br>

**cannux-artwork** : Tuque et l'identité visuelle de Cannux : logos, fonds d'écran, thèmes de démarrage GRUB et Plymouth.

> **État : débuts.** Les illustrations sources de Tuque, les icônes du site Web et les images GitHub sont ici. Les thèmes de démarrage, les fonds d'écran et le paquet Debian restent à venir.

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

Pour modifier les illustrations, modifiez-les d'abord ici, puis mettez à jour les copies là où elles sont utilisées.

#### Utilisation

Prévu à la phase 6. Les illustrations sont sous licence CC BY-SA 4.0. Le nom Cannux et Tuque sont aussi visés par la politique sur les marques du projet, dans le [dépôt principal](https://github.com/cannux/cannux).

#### Contribuer

Les contributions sont les bienvenues. Veuillez lire le [guide de contribution](https://github.com/cannux/.github/blob/main/CONTRIBUTING.md) et la [politique de sécurité](https://github.com/cannux/.github/blob/main/SECURITY.md) et respecter le [code de conduite](https://github.com/cannux/.github/blob/main/CODE_OF_CONDUCT.md). Toutes les validations (commits) doivent être signées.

#### Licence

[Creative Commons Attribution - Partage dans les mêmes conditions 4.0 International](LICENCE) (CC BY-SA 4.0)

</details>

<p align="center"><sub>Part of <a href="https://cannux.ca/">Cannux</a>, a community-run sovereign Canadian Linux distribution · Not affiliated with the Government of Canada</sub></p>
