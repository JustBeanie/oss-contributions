<div align="center">

# [![Beanie's Open Source Contributions](assets/header.webp)](https://justbeanie.github.io/oss-contributions/)

<!-- totals -->
| Merged pull requests | Outside projects | Pull requests opened | Average per project |
|:---:|:---:|:---:|:---:|
| **27** | **5** | **358** | **5.4** |
<!-- /totals -->

[**See the site**](https://justbeanie.github.io/oss-contributions/) · [Marketplace projects](#in-the-home-assistant-marketplace-by-default) · [Highlights](#highlights) · [Every merged change](#every-merged-change)

</div>

I'm Josh Beanie. I mostly build for Home Assistant, and when I hit a problem in somebody else's project I try to send back a fix. This is the record of those changes.

## In the Home Assistant marketplace by default

These two were accepted into the store that comes with Home Assistant, so anyone can find and install them without adding a repository first.

<!-- marketplace -->
| Project | What it does | Downloads | |
|---|---|---|---|
| [**Timer Panel Card**](https://justbeanie.github.io/timer-panel-card/) | Shows a Home Assistant timer as one panel, with a live countdown. | **135** | [Install](https://my.home-assistant.io/redirect/hacs_repository/?owner=JustBeanie&repository=timer-panel-card&category=frontend) |
| [**HA Wrapped**](https://justbeanie.github.io/ha-wrapped-integration/) | A year in review for your home, built from its own history. | **17** | [Install](https://my.home-assistant.io/redirect/hacs_repository/?owner=JustBeanie&repository=ha-wrapped-integration&category=integration) |
<!-- /marketplace -->

## Highlights

<!-- featured -->
- **[Put floor plans behind a login](https://github.com/Hogster/BPS/pull/58)** in Hogster/BPS. Home Assistant served floor-plan images to anyone with the address. They now need a sign-in, and existing images move over by themselves.
- **[Let operators choose how articles are fetched](https://github.com/wasi-master/13ft/pull/55)** in wasi-master/13ft. Adds an optional outside fetcher, so self-hosters can apply their own network rules. Its pages open in a sandbox that blocks scripts.
- **[Handle an empty selection](https://github.com/kschlichter/Home-Assistant-Inovelli-Effects-and-Colors/pull/96)** in kschlichter/Home-Assistant-Inovelli-Effects-and-Colors. Fixes a template error that filled the Home Assistant log when a script call matched no light switches.
- **[Turn an energy monitor script into a web app](https://github.com/ch0ppy35/pyTed/pull/1)** in ch0ppy35/pyTed. The first of many changes to pyTed, a Flask app for the TED home energy monitor, built together with its owner.
<!-- /featured -->

## Every merged change

<!-- merged -->
| Project | Pull request | Change | Merged |
|---|---|---|---|
| [wasi-master/13ft](https://github.com/wasi-master/13ft) | [#55](https://github.com/wasi-master/13ft/pull/55) | Allow an operator-configured article fetcher | 2026-12-25 |
| [hacs/default](https://github.com/hacs/default) | [#15625](https://github.com/hacs/default/pull/15625) | Adds new integration \[JustBeanie/ha-wrapped-integration\] | 2026-12-18 |
| [Hogster/BPS](https://github.com/Hogster/BPS) | [#58](https://github.com/Hogster/BPS/pull/58) | Serve floor-plan images behind auth instead of from www/ | 2026-11-28 |
| [kschlichter/Home-Assistant-Inovelli-Effects-and-Colors](https://github.com/kschlichter/Home-Assistant-Inovelli-Effects-and-Colors) | [#96](https://github.com/kschlichter/Home-Assistant-Inovelli-Effects-and-Colors/pull/96) | Guard empty selector list when selector\_mode is 'all' | 2026-11-24 |
| [hacs/default](https://github.com/hacs/default) | [#14348](https://github.com/hacs/default/pull/14348) | Adds new plugin \[JustBeanie/timer-panel-card\] | 2026-11-17 |
| [ch0ppy35/pyTed](https://github.com/ch0ppy35/pyTed) | [#96](https://github.com/ch0ppy35/pyTed/pull/96) | add rounding | 2020-08-25 |
| [ch0ppy35/pyTed](https://github.com/ch0ppy35/pyTed) | [#95](https://github.com/ch0ppy35/pyTed/pull/95) | fix frontend | 2020-08-25 |
| [ch0ppy35/pyTed](https://github.com/ch0ppy35/pyTed) | [#94](https://github.com/ch0ppy35/pyTed/pull/94) | add tax to fromend bill list | 2020-08-25 |
| [ch0ppy35/pyTed](https://github.com/ch0ppy35/pyTed) | [#92](https://github.com/ch0ppy35/pyTed/pull/92) | 1.5 | 2020-08-24 |
| [ch0ppy35/pyTed](https://github.com/ch0ppy35/pyTed) | [#91](https://github.com/ch0ppy35/pyTed/pull/91) | Bill charts | 2020-08-24 |
| [ch0ppy35/pyTed](https://github.com/ch0ppy35/pyTed) | [#76](https://github.com/ch0ppy35/pyTed/pull/76) | Version 1.1 | 2020-04-12 |
| [ch0ppy35/pyTed](https://github.com/ch0ppy35/pyTed) | [#75](https://github.com/ch0ppy35/pyTed/pull/75) | Bill graphs | 2020-04-12 |
| [ch0ppy35/pyTed](https://github.com/ch0ppy35/pyTed) | [#67](https://github.com/ch0ppy35/pyTed/pull/67) | Release 1-0 | 2020-03-07 |
| [ch0ppy35/pyTed](https://github.com/ch0ppy35/pyTed) | [#66](https://github.com/ch0ppy35/pyTed/pull/66) | Release 1 0 prep | 2020-03-07 |
| [ch0ppy35/pyTed](https://github.com/ch0ppy35/pyTed) | [#63](https://github.com/ch0ppy35/pyTed/pull/63) | Release 1 0 prep | 2020-03-03 |
| [ch0ppy35/pyTed](https://github.com/ch0ppy35/pyTed) | [#62](https://github.com/ch0ppy35/pyTed/pull/62) | Release 1 0 prep | 2020-03-02 |
| [ch0ppy35/pyTed](https://github.com/ch0ppy35/pyTed) | [#42](https://github.com/ch0ppy35/pyTed/pull/42) | fix date | 2020-02-07 |
| [ch0ppy35/pyTed](https://github.com/ch0ppy35/pyTed) | [#39](https://github.com/ch0ppy35/pyTed/pull/39) | Refactor cont | 2020-02-06 |
| [ch0ppy35/pyTed](https://github.com/ch0ppy35/pyTed) | [#33](https://github.com/ch0ppy35/pyTed/pull/33) | Billing | 2020-01-31 |
| [ch0ppy35/pyTed](https://github.com/ch0ppy35/pyTed) | [#31](https://github.com/ch0ppy35/pyTed/pull/31) | Qol | 2020-01-28 |
| [ch0ppy35/pyTed](https://github.com/ch0ppy35/pyTed) | [#29](https://github.com/ch0ppy35/pyTed/pull/29) | Gauge &amp; Misc | 2020-01-26 |
| [ch0ppy35/pyTed](https://github.com/ch0ppy35/pyTed) | [#20](https://github.com/ch0ppy35/pyTed/pull/20) | Patch #002 | 2020-01-25 |
| [ch0ppy35/pyTed](https://github.com/ch0ppy35/pyTed) | [#19](https://github.com/ch0ppy35/pyTed/pull/19) | Misc | 2020-01-22 |
| [ch0ppy35/pyTed](https://github.com/ch0ppy35/pyTed) | [#18](https://github.com/ch0ppy35/pyTed/pull/18) | Minorpatches | 2020-01-21 |
| [ch0ppy35/pyTed](https://github.com/ch0ppy35/pyTed) | [#9](https://github.com/ch0ppy35/pyTed/pull/9) | Front end work &amp; clean up | 2020-01-17 |
| [ch0ppy35/pyTed](https://github.com/ch0ppy35/pyTed) | [#3](https://github.com/ch0ppy35/pyTed/pull/3) | add query &amp; templates | 2020-01-16 |
| [ch0ppy35/pyTed](https://github.com/ch0ppy35/pyTed) | [#1](https://github.com/ch0ppy35/pyTed/pull/1) | Converted to Flask app | 2020-01-14 |
<!-- /merged -->

## Waiting for review

<!-- open -->
| Project | Pull request | Change | Opened |
|---|---|---|---|
| [ran-j/PS2Recomp](https://github.com/ran-j/PS2Recomp) | [#496](https://github.com/ran-j/PS2Recomp/pull/496) | IOP sysclib: \_wmemcopy and \_wmemset take their size in bytes | 2026-12-28 |
| [agittins/bermuda](https://github.com/agittins/bermuda) | [#910](https://github.com/agittins/bermuda/pull/910) | fix: drop integration\_blueprint placeholder attribution (jsonplaceholder URL) | 2026-12-02 |
| [albertogeniola/meross-homeassistant](https://github.com/albertogeniola/meross-homeassistant) | [#611](https://github.com/albertogeniola/meross-homeassistant/pull/611) | Migrate climate temperature properties to native\_\* (HA 2027.11 deprecation) | 2026-11-20 |
<!-- /open -->

## More of my own projects

These aren't part of the count above.

<!-- projects -->
| Project | What it does | |
|---|---|---|
| [**ToneWatch**](https://justbeanie.github.io/tonewatch/) | Listens for two-tone radio pages, records them and sends alerts. | [Code](https://github.com/JustBeanie/tonewatch) |
| [**Home Assistant Apps**](https://justbeanie.github.io/ha-addons/) | Self-hosted apps for docs, ambient light, radio pages and building automation. | [Code](https://github.com/JustBeanie/ha-addons) |
| [**Volcano Hybrid**](https://justbeanie.github.io/hass-volcano-hybrid/) | Controls a Volcano Hybrid from Home Assistant over Bluetooth. | [Code](https://github.com/JustBeanie/hass-volcano-hybrid) |
| [**Beanie's Skills**](https://justbeanie.github.io/beanies-skills/) | General ways of working for coding agents, written from scratch. | [Code](https://github.com/JustBeanie/beanies-skills) |
<!-- /projects -->

## What counts

- The pull request is public, merged and in a repository I don't own.
- It changes at least one line. Merges that only sync branches are left out.
- A merged change stays on the list even if its repository is later deleted or made private.

I had direct write access to `ch0ppy35/pyTed`, where all of the 2020 changes are. The two `hacs/default` changes add my own projects to the Home Assistant community store.

## How it stays current

Once a week, a [workflow](.github/workflows/site.yml) asks GitHub for new pull requests, updates [the data](data/contributions.json) and rewrites this page and the site. To do the same by hand:

```sh
GITHUB_TOKEN=$(gh auth token) python scripts/update.py
```

The highlights and project descriptions are written by hand in [`data/highlights.json`](data/highlights.json). After editing them, run `python scripts/update.py --offline`.

The header is in Alpine Wave, the style my projects share. Each stone in the cairn stands for a project I’ve contributed to. The art was made with an image generator, and [`scripts/gen_banner.py`](scripts/gen_banner.py) cuts it into the layers that move on the site.

The idea comes from [Aaqib's OSS Contributions](https://github.com/AAQIB-LOCAL/Aaqib-OSS-Contributions). Nothing here is copied from it.

## License

[Apache 2.0](LICENSE)
