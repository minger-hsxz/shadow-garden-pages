# Shadow Garden Notes (*The Eminence in Shadow*) (Unofficial)

**Version:** [0.1.2](VERSION) · [Changelog](CHANGELOG.md) (Chinese)

**Languages:** [中文](README.md) · **English** · [日本語](README.ja.md)

**Browse online:** [https://minger-hsxz.github.io/shadow-garden-pages/](https://minger-hsxz.github.io/shadow-garden-pages/)

> **Language note:** This English file is only a guide to the repository. **Almost all pages, notes, and data inside are written in Chinese.** Some fields keep English or Japanese originals (names, quotes, official lines). Native English or Japanese speakers who can help check, translate, or unify terms are very welcome—see [CONTRIBUTING.md](CONTRIBUTING.md) (Chinese).

<p align="center">
  <img src="assets/readme/slime-dafeiyu.png" alt="Decorative art · slime Dafeiyu variant" width="300">
  &nbsp;&nbsp;
  <img src="assets/readme/demon-dafeiyu.png" alt="Decorative art · demonized Dafeiyu variant" width="300">
</p>

<p align="center"><em>Header mascots: because AI took a deep part in organizing this repo, we made a few “Shadow Garden–styled” AI-girl variants (slime / demonized · Dafeiyu &amp; GPT-chan) and use them as unofficial mascots. Not official key art; the chibi designs reference <a href="https://space.bilibili.com/23315338">这个刀子真甜</a>, with upstream designs by ZipZipPipe and 上善无形—see credit at the end.</em></p>

### Aim of this collection

The goal is a **single unified dump** of notes and visualizations—not a second wiki-style guide split by story arc or medium. The plot timeline especially keeps the light-novel main line and *Seven Shadows Chronicles* (and similar) **mixed on one chronological axis**; finer splits appear only where one in-world year got too dense to browse. Missing events should be added to that same timeline.

Part of the material is already organized, so it is going public. **This release is still very incomplete.** Many entries were recorded over time by one person; careful cross-checks against the source take a lot of time, so errors, outdated notes, and unmarked speculation are likely. Fixes, sources, and new entries are welcome.

GitHub is mainly for convenience: no need to host a separate site, and GitHub Pages can serve the static HTML. Wiki-style sites are harder to style, so shipping the existing visualizations here is simpler.

The pages are also meant for **lookup**: character dossiers, birthday calendar, timeline, and similar views mostly include search or filters, so you can find entries by name, alias, faction, era, and so on.

### How this was put together

The base mixes long-term personal collecting/checking with **sites and public materials found via AI search**. **AI also took a deep role in organizing** that base—page structure, data merging, drafting, cross-links, and packaging for open source. Canon remains the original work / official sites; AI search results, generated text, and unchecked items may be wrong—please verify yourself. And because AI really did help, the Shadow Garden–styled AI-girl images at the top double as this repo’s unofficial mascots (see header caption and credit below).

The maintainer **has not installed or played the mobile game**. Much in-game character info and card data comes from official sites, wiki/guide sites, and other third parties, and **may be inaccurate or out of date**.

Light-novel coverage follows the **bunkobon (print) edition**, **not the web novel** (plots and details can differ). Volumes 6–7 supplements mainly follow the **Chinese fan translation and name choices** of [天禅子图文](https://space.bilibili.com/7410045/upload/opus).

### On Chinese name translations

Chinese character/place names in this repo currently come from **several different translations** and are **inconsistent**. They will be cleaned up later; treat them as temporary labels, not a standard glossary.

> Fan project, unaffiliated with KADOKAWA, Daisuke Aizawa, Aiming, etc. Official art, screenshots, and trademarks belong to their rights holders—see [NOTICE.md](NOTICE.md) (Chinese).

## How to open

<p align="center">
  <img src="assets/readme/slime-gpt.png" alt="Decorative art · slime GPT-chan variant" width="220">
</p>

1. Clone or download the repo.
2. Open root **[index.html](index.html)** in a browser (hub page; UI is Chinese).
3. For GitHub Pages: Settings → Pages → deploy from the repository root (`index.html`).

After editing birthday / schedule / relationship data, run in `可视化/`:

```text
python _build_html.py
```

(Python 3.9+; skip if you are not changing data.)

## Layout

| Path | Contents |
|------|----------|
| [index.html](index.html) | **Visualization hub** |
| `角色设定卡/` | Character dossiers (`profiles.json`); searchable text profiles (`profiles_no_art.json`); art assets |
| `可视化/` | Birthdays, personal rooms, relationships, Vol. 7 factions, Knights of Rounds seats, Begarta Seven Swords; `3D模型/` is the **3D item gallery (beta)**; `世界地图/` is the **world map (beta)** |
| `时间线/` | Story timeline / table (incl. bunko Vol. 6–7 supplements; *Seven Shadows Chronicles* Parts 1–2 from the source column, Parts 3–5 added later); plus a separate **Earth arc timeline** (bunko edition, "ECC" Earth-calendar, kept on its own page because it runs on a different world's calendar) |
| `手游官网关系图/` | Mobile-game org chart notes (source for the relationship page) |
| `assets/readme/` | README mascot / decorative images (Shadow Garden–styled AI girls) |

Only **visualization-related** material is open-sourced here—not the longer analysis essays or unofficial news translations, and not birthday tables for other works.

## Related project

The DeepSeek Harness theme plugin lives in a separate repo: [dsh-eminence](https://github.com/minger-hsxz/dsh-eminence). It currently covers personal-room schedules, birthdays, and all-ages one-on-one character chat; skins and other Shadow Garden visual elements may be added later.

<p align="center">
  <img src="assets/readme/demon-gpt.png" alt="Decorative art · demonized GPT-chan variant" width="220">
</p>

## Known gaps / TODO

1. **Nina’s voice actress:** still no reliably verifiable source. A guess (Konomi Kohara) is filled in and marked “speculation, unconfirmed”—do not treat it as fact (see `cv` and `field_note` on Nina in `profiles.json`).
2. Many ***Seven Shadows Chronicles*** characters lack dossiers—mainly missing art; no attempt yet to pull game 3D models (the 3D item gallery is live as a beta, but only holds fan-made / CC0 models for now).
3. **Much content is unverified.** Speculation, secondary sources, and canon may be mixed; check the original / official sites before citing.
4. **Name translations not unified**—column notes, 天禅子 fan TL, official/community habits, etc.
5. **Mobile-game data is often third-party**—the maintainer does not play the game; card/profile fields may be wrong or stale.
6. **Country maps and other geography:** a world map is up as a beta. The base map and clouds are currently AI-generated, and edge detection still differs somewhat from the earlier reconstruction. Clouds stay fully on, and clicking a country shows its notes. Political systems and similar notes are still pending.

More contribution notes: [CONTRIBUTING.md](CONTRIBUTING.md) (Chinese). Native speakers of Japanese or English are especially welcome to help with terminology and source checks.

## License (summary)

- Original prose, page markup, and scripts in this repo: see `LICENSE` (reuse with credit).
- Official art, screenshots, third-party column images: remain with their rights holders; non-commercial reference only; will remove on request.
- Images under `assets/readme/` and the tab icons are **Shadow Garden–styled AI-girl variants** (Dafeiyu, GPT-chan, etc.): made that way because AI helped organize this repo, and used as unofficial mascots; not official art; non-commercial display only. These images are **chibi** restyles. They directly reference **这个刀子真甜**’s chibi Dafeiyu and chibi GPT dragon girl ([Bilibili](https://space.bilibili.com/23315338); the creator states the chibi characters are their own fan derivative, [BV1v4k4zZE2U](https://www.bilibili.com/video/BV1v4k4zZE2U/)). Upstream: **上善无形**’s original whale girl “溟月” ([Bilibili](https://space.bilibili.com/4456176); stated license [CC BY-NC-SA 4.0](https://www.bilibili.com/opus/1231977657712771073)) and **ZipZipPipe**’s maid whale-girl and GPT / white-dragon girl designs ([Bilibili](https://space.bilibili.com/4168597) · [Pixiv](https://www.pixiv.net/users/18604994)). ZipZipPipe allows sharing and re-creation ([BV1bARXBYEZz](https://www.bilibili.com/video/BV1bARXBYEZz/)); that is **not** CC0/MIT. Credit required; non-commercial; commercial use needs written permission. Checked posts by 这个刀子真甜 do not state a separate CC/MIT license. Full chain: [NOTICE.md](NOTICE.md). See also [lmy414/ai-chan-sheets](https://github.com/lmy414/ai-chan-sheets), [shuaizenge/ai-girls](https://github.com/shuaizenge/ai-girls).
