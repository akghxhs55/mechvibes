<h3 align="center">
	<img src="https://raw.githubusercontent.com/catppuccin/catppuccin/main/assets/logos/exports/1544x1544_circle.png" width="100" alt="Logo"/><br/>
	<img src="https://raw.githubusercontent.com/catppuccin/catppuccin/main/assets/misc/transparent.png" height="30" width="0px"/>
	Catppuccin for <a href="https://github.com/hainguyents13/mechvibes">Mechvibes</a>
	<img src="https://raw.githubusercontent.com/catppuccin/catppuccin/main/assets/misc/transparent.png" height="30" width="0px"/>
</h3>

<p align="center">
	<a href="https://github.com/akghxhs55/catppuccin-mechvibes/stargazers"><img src="https://img.shields.io/github/stars/akghxhs55/catppuccin-mechvibes?colorA=363a4f&colorB=b7bdf8&style=for-the-badge" alt="Stars"></a>
	<a href="https://github.com/akghxhs55/catppuccin-mechvibes/issues"><img src="https://img.shields.io/github/issues/akghxhs55/catppuccin-mechvibes?colorA=363a4f&colorB=f5a97f&style=for-the-badge" alt="Issues"></a>
	<a href="https://github.com/akghxhs55/catppuccin-mechvibes/contributors"><img src="https://img.shields.io/github/contributors/akghxhs55/catppuccin-mechvibes?colorA=363a4f&colorB=a6da95&style=for-the-badge" alt="Contributors"></a>
</p>

<p align="center">
	<img src="assets/preview.webp" width="450" alt="Mechvibes in all four Catppuccin flavors"/>
</p>

> [!NOTE]
> This is an unofficial community port. It is not affiliated with Catppuccin or Mechvibes.

## Previews

<details>
<summary>🌻 Latte</summary>
<img src="assets/latte.webp" width="450" alt="Catppuccin Latte"/>
</details>
<details>
<summary>🪴 Frappé</summary>
<img src="assets/frappe.webp" width="450" alt="Catppuccin Frappé"/>
</details>
<details>
<summary>🌺 Macchiato</summary>
<img src="assets/macchiato.webp" width="450" alt="Catppuccin Macchiato"/>
</details>
<details>
<summary>🌿 Mocha</summary>
<img src="assets/mocha.webp" width="450" alt="Catppuccin Mocha"/>
</details>

## Usage

Requires Mechvibes 3.3.0 or later.

1. Download the flavor of your choice:
   [🌻 Latte](themes/catppuccin-latte.mvtheme),
   [🪴 Frappé](themes/catppuccin-frappe.mvtheme),
   [🌺 Macchiato](themes/catppuccin-macchiato.mvtheme) or
   [🌿 Mocha](themes/catppuccin-mocha.mvtheme).
2. In Mechvibes, open **Customize** and click **Import**, or drop the file on the window.
3. Click **Use this theme**.

Each theme sets the colors and the logo style. To keep your own logo, untick **Logo** in the import dialog.

## Building

The themes are generated from [`mechvibes.tera`](mechvibes.tera) with [Whiskers](https://whiskers.catppuccin.com), then packed into `.mvtheme` files with Python:

```sh
whiskers mechvibes.tera
python pack.py
```

The default accent is Mauve. To use another one, replace the first command with:

```sh
whiskers mechvibes.tera --overrides '{"accent": "blue"}'
```

## 💝 Thanks to

- [akghxhs55](https://github.com/akghxhs55)

&nbsp;

<p align="center">
	<img src="https://raw.githubusercontent.com/catppuccin/catppuccin/main/assets/footers/gray0_ctp_on_line.svg?sanitize=true" alt=""/>
</p>

<p align="center">
	<a href="LICENSE"><img src="https://img.shields.io/static/v1.svg?style=for-the-badge&label=License&message=MIT&logoColor=d9e0ee&colorA=363a4f&colorB=b7bdf8" alt="MIT License"/></a>
</p>
