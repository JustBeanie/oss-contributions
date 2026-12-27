---
title: Merged pull requests by Josh Beanie
description: Changes Josh Beanie has made to other people's open source projects
hide:
  - navigation
  - toc
hero:
  title: |
    Beanie’s
    Open Source
  accent: Contributions
  text: The fixes and features I’ve sent to other people’s projects.
  size: [1942, 809]
  layers: # scripts/gen_banner.py cuts them
    - images/sky.webp
    - images/range.webp
    - images/forest.webp
    - images/cairn.webp
  actions:
    - label: See every change
      url: "#changes"
    - label: My marketplace projects
      url: "#marketplace"
---

<section class="guide-block" id="stats" markdown>

<!-- totals -->
<ul class="stats">
<li><a href="#changes"><b>Merged pull requests</b><strong data-value="27">27</strong><span class="note">In other people’s projects</span><span class="more">5 in 2026, 22 in 2020</span></a></li>
<li><a href="#active"><b>Outside projects</b><strong data-value="5">5</strong><span class="note">Different repositories</span><span class="more">pyTed, HACS, BPS and more</span></a></li>
<li><a href="https://github.com/search?type=pullrequests&amp;q=is%3Apr+is%3Apublic+author%3AJustBeanie"><b>Pull requests opened</b><strong data-value="350">350</strong><span class="note">Everywhere public, my own projects included</span><span class="more">8% are merged changes for other people</span></a></li>
<li><a href="#active"><b>Average per project</b><strong data-value="5.4">5.4</strong><span class="note">Merged pull requests</span><span class="more">pyTed alone has 22</span></a></li>
</ul>
<!-- /totals -->

<div class="split" markdown>
<div markdown>

## Most active projects { #active }

<!-- breakdown -->
<ol class="bars">
<li><a href="https://github.com/ch0ppy35/pyTed">ch0ppy35/pyTed</a><span class="bar" aria-hidden="true"><i style="width: 100.0%"></i></span><b>22</b></li>
<li><a href="https://github.com/hacs/default">hacs/default</a><span class="bar" aria-hidden="true"><i style="width: 9.1%"></i></span><b>2</b></li>
<li><a href="https://github.com/Hogster/BPS">Hogster/BPS</a><span class="bar" aria-hidden="true"><i style="width: 4.5%"></i></span><b>1</b></li>
<li><a href="https://github.com/kschlichter/Home-Assistant-Inovelli-Effects-and-Colors">kschlichter/Home-Assistant-Inovelli-Effects-and-Colors</a><span class="bar" aria-hidden="true"><i style="width: 4.5%"></i></span><b>1</b></li>
<li><a href="https://github.com/wasi-master/13ft">wasi-master/13ft</a><span class="bar" aria-hidden="true"><i style="width: 4.5%"></i></span><b>1</b></li>
</ol>
<!-- /breakdown -->

</div>
<div markdown>

## What counts

A change is listed when it’s public, merged, in a repository I don’t own, and changes at least one line. It stays listed even if that repository later disappears.

<dl class="rules">
<div><dt>Source</dt><dd><a href="https://github.com/JustBeanie/oss-contributions/blob/master/data/contributions.json">data/contributions.json</a></dd></div>
<div><dt>Updated</dt><dd>Every Monday, from GitHub</dd></div>
<div><dt>Left out</dt><dd>Closed pull requests, my own repositories and empty merges. Open ones are listed separately.</dd></div>
</dl>

</div>
</div>

</section>

<section class="guide-block" id="marketplace" markdown>

## In the Home Assistant marketplace by default

These two were accepted into the store that comes with Home Assistant, so anyone can find and install them without adding a repository first.

<!-- marketplace -->
<ul class="market">
<li><a href="https://justbeanie.github.io/timer-panel-card/"><span class="bn-window"><img src="images/timer-panel-card.webp" alt="" loading="lazy" width="730" height="456"></span><strong>Timer Panel Card</strong></a><p>Shows a Home Assistant timer as one panel, with a live countdown.</p><p class="downloads"><b>134</b> downloads</p><p class="market-links"><a href="https://my.home-assistant.io/redirect/hacs_repository/?owner=JustBeanie&repository=timer-panel-card&category=frontend"><img src="https://my.home-assistant.io/badges/hacs_repository.svg" alt="Open Timer Panel Card in the Home Assistant marketplace"></a><a href="https://github.com/hacs/default/pull/14348">See when it was accepted</a></p></li>
<li><a href="https://justbeanie.github.io/ha-wrapped-integration/"><span class="bn-window"><img src="images/ha-wrapped.webp" alt="" loading="lazy" width="730" height="456"></span><strong>HA Wrapped</strong></a><p>A year in review for your home, built from its own history.</p><p class="downloads">Downloads are counted from the next release</p><p class="market-links"><a href="https://my.home-assistant.io/redirect/hacs_repository/?owner=JustBeanie&repository=ha-wrapped-integration&category=integration"><img src="https://my.home-assistant.io/badges/hacs_repository.svg" alt="Open HA Wrapped in the Home Assistant marketplace"></a><a href="https://github.com/hacs/default/pull/15625">See when it was accepted</a></p></li>
</ul>
<!-- /marketplace -->

</section>

<section class="guide-block" id="highlights" markdown>

## Highlights in other people’s projects

<!-- featured -->
<ul class="picks">
<li><a href="https://github.com/Hogster/BPS/pull/58"><span class="bn-window"><img src="images/bps.webp" alt="A floor plan with a glowing beacon, carved into a snowy stone" loading="lazy" width="1000" height="625"></span><strong>Put floor plans behind a login</strong><small>Hogster/BPS #58</small><span>Home Assistant served floor-plan images to anyone with the address. They now need a sign-in, and existing images move over by themselves.</span></a></li>
<li><a href="https://github.com/wasi-master/13ft/pull/55"><span class="bn-window"><img src="images/13ft.webp" alt="A ladder leaning over a brick wall beside a newspaper, carved into a snowy stone" loading="lazy" width="1000" height="625"></span><strong>Let operators choose how articles are fetched</strong><small>wasi-master/13ft #55</small><span>Adds an optional outside fetcher, so self-hosters can apply their own network rules. Its pages open in a sandbox that blocks scripts.</span></a></li>
<li><a href="https://github.com/kschlichter/Home-Assistant-Inovelli-Effects-and-Colors/pull/96"><span class="bn-window"><img src="images/inovelli.webp" alt="A light switch with a violet and green light bar, carved into a snowy stone" loading="lazy" width="1000" height="625"></span><strong>Handle an empty selection</strong><small>kschlichter/Home-Assistant-Inovelli-Effects-and-Colors #96</small><span>Fixes a template error that filled the Home Assistant log when a script call matched no light switches.</span></a></li>
<li><a href="https://github.com/ch0ppy35/pyTed/pull/1"><span class="bn-window"><img src="images/pyted.webp" alt="An old electricity meter with four dials, carved into a snowy stone" loading="lazy" width="1000" height="625"></span><strong>Turn an energy monitor script into a web app</strong><small>ch0ppy35/pyTed #1</small><span>The first of many changes to pyTed, a Flask app for the TED home energy monitor, built together with its owner.</span></a></li>
</ul>
<!-- /featured -->

</section>

<section class="guide-block" id="changes" markdown>

## Every merged change

<!-- merged -->
<form class="ledger-tools" role="search" hidden>
<label>Search<input type="search" autocomplete="off"></label>
<label>Project<select name="project"><option value="">All projects</option><option value="ch0ppy35/pyTed">ch0ppy35/pyTed</option><option value="hacs/default">hacs/default</option><option value="Hogster/BPS">Hogster/BPS</option><option value="kschlichter/Home-Assistant-Inovelli-Effects-and-Colors">kschlichter/Home-Assistant-Inovelli-Effects-and-Colors</option><option value="wasi-master/13ft">wasi-master/13ft</option></select></label>
<label>Sort by<select name="sort"><option value="newest">Newest first</option><option value="oldest">Oldest first</option><option value="project">Project, A to Z</option><option value="most">Most changes first</option><option value="high">Pull request number, high to low</option><option value="low">Pull request number, low to high</option></select></label>
<label class="short">Rows<select name="rows"><option>10</option><option>25</option><option>50</option><option>100</option></select></label>
</form>
<div class="ledger-scroll" role="region" aria-label="Merged pull requests" tabindex="0"><table class="ledger" id="ledger"><thead><tr><th scope="col">Project</th><th scope="col">Pull request</th><th scope="col">Change</th><th scope="col">Merged</th></tr></thead><tbody>
<tr data-project="wasi-master/13ft" data-number="55"><td><a href="https://github.com/wasi-master/13ft">wasi-master/13ft</a></td><td><a href="https://github.com/wasi-master/13ft/pull/55">#55</a></td><td>Allow an operator-configured article fetcher</td><td><time datetime="2026-12-25">2026-12-25</time></td></tr>
<tr data-project="hacs/default" data-number="15625"><td><a href="https://github.com/hacs/default">hacs/default</a></td><td><a href="https://github.com/hacs/default/pull/15625">#15625</a></td><td>Adds new integration [JustBeanie/ha-wrapped-integration]</td><td><time datetime="2026-12-18">2026-12-18</time></td></tr>
<tr data-project="Hogster/BPS" data-number="58"><td><a href="https://github.com/Hogster/BPS">Hogster/BPS</a></td><td><a href="https://github.com/Hogster/BPS/pull/58">#58</a></td><td>Serve floor-plan images behind auth instead of from www/</td><td><time datetime="2026-11-28">2026-11-28</time></td></tr>
<tr data-project="kschlichter/Home-Assistant-Inovelli-Effects-and-Colors" data-number="96"><td><a href="https://github.com/kschlichter/Home-Assistant-Inovelli-Effects-and-Colors">kschlichter/Home-Assistant-Inovelli-Effects-and-Colors</a></td><td><a href="https://github.com/kschlichter/Home-Assistant-Inovelli-Effects-and-Colors/pull/96">#96</a></td><td>Guard empty selector list when selector_mode is &#x27;all&#x27;</td><td><time datetime="2026-11-24">2026-11-24</time></td></tr>
<tr data-project="hacs/default" data-number="14348"><td><a href="https://github.com/hacs/default">hacs/default</a></td><td><a href="https://github.com/hacs/default/pull/14348">#14348</a></td><td>Adds new plugin [JustBeanie/timer-panel-card]</td><td><time datetime="2026-11-17">2026-11-17</time></td></tr>
<tr data-project="ch0ppy35/pyTed" data-number="96"><td><a href="https://github.com/ch0ppy35/pyTed">ch0ppy35/pyTed</a></td><td><a href="https://github.com/ch0ppy35/pyTed/pull/96">#96</a></td><td>add rounding</td><td><time datetime="2020-08-25">2020-08-25</time></td></tr>
<tr data-project="ch0ppy35/pyTed" data-number="95"><td><a href="https://github.com/ch0ppy35/pyTed">ch0ppy35/pyTed</a></td><td><a href="https://github.com/ch0ppy35/pyTed/pull/95">#95</a></td><td>fix frontend</td><td><time datetime="2020-08-25">2020-08-25</time></td></tr>
<tr data-project="ch0ppy35/pyTed" data-number="94"><td><a href="https://github.com/ch0ppy35/pyTed">ch0ppy35/pyTed</a></td><td><a href="https://github.com/ch0ppy35/pyTed/pull/94">#94</a></td><td>add tax to fromend bill list</td><td><time datetime="2020-08-25">2020-08-25</time></td></tr>
<tr data-project="ch0ppy35/pyTed" data-number="92"><td><a href="https://github.com/ch0ppy35/pyTed">ch0ppy35/pyTed</a></td><td><a href="https://github.com/ch0ppy35/pyTed/pull/92">#92</a></td><td>1.5</td><td><time datetime="2020-08-24">2020-08-24</time></td></tr>
<tr data-project="ch0ppy35/pyTed" data-number="91"><td><a href="https://github.com/ch0ppy35/pyTed">ch0ppy35/pyTed</a></td><td><a href="https://github.com/ch0ppy35/pyTed/pull/91">#91</a></td><td>Bill charts</td><td><time datetime="2020-08-24">2020-08-24</time></td></tr>
<tr data-project="ch0ppy35/pyTed" data-number="76"><td><a href="https://github.com/ch0ppy35/pyTed">ch0ppy35/pyTed</a></td><td><a href="https://github.com/ch0ppy35/pyTed/pull/76">#76</a></td><td>Version 1.1</td><td><time datetime="2020-04-12">2020-04-12</time></td></tr>
<tr data-project="ch0ppy35/pyTed" data-number="75"><td><a href="https://github.com/ch0ppy35/pyTed">ch0ppy35/pyTed</a></td><td><a href="https://github.com/ch0ppy35/pyTed/pull/75">#75</a></td><td>Bill graphs</td><td><time datetime="2020-04-12">2020-04-12</time></td></tr>
<tr data-project="ch0ppy35/pyTed" data-number="67"><td><a href="https://github.com/ch0ppy35/pyTed">ch0ppy35/pyTed</a></td><td><a href="https://github.com/ch0ppy35/pyTed/pull/67">#67</a></td><td>Release 1-0</td><td><time datetime="2020-03-07">2020-03-07</time></td></tr>
<tr data-project="ch0ppy35/pyTed" data-number="66"><td><a href="https://github.com/ch0ppy35/pyTed">ch0ppy35/pyTed</a></td><td><a href="https://github.com/ch0ppy35/pyTed/pull/66">#66</a></td><td>Release 1 0 prep</td><td><time datetime="2020-03-07">2020-03-07</time></td></tr>
<tr data-project="ch0ppy35/pyTed" data-number="63"><td><a href="https://github.com/ch0ppy35/pyTed">ch0ppy35/pyTed</a></td><td><a href="https://github.com/ch0ppy35/pyTed/pull/63">#63</a></td><td>Release 1 0 prep</td><td><time datetime="2020-03-03">2020-03-03</time></td></tr>
<tr data-project="ch0ppy35/pyTed" data-number="62"><td><a href="https://github.com/ch0ppy35/pyTed">ch0ppy35/pyTed</a></td><td><a href="https://github.com/ch0ppy35/pyTed/pull/62">#62</a></td><td>Release 1 0 prep</td><td><time datetime="2020-03-02">2020-03-02</time></td></tr>
<tr data-project="ch0ppy35/pyTed" data-number="42"><td><a href="https://github.com/ch0ppy35/pyTed">ch0ppy35/pyTed</a></td><td><a href="https://github.com/ch0ppy35/pyTed/pull/42">#42</a></td><td>fix date</td><td><time datetime="2020-02-07">2020-02-07</time></td></tr>
<tr data-project="ch0ppy35/pyTed" data-number="39"><td><a href="https://github.com/ch0ppy35/pyTed">ch0ppy35/pyTed</a></td><td><a href="https://github.com/ch0ppy35/pyTed/pull/39">#39</a></td><td>Refactor cont</td><td><time datetime="2020-02-06">2020-02-06</time></td></tr>
<tr data-project="ch0ppy35/pyTed" data-number="33"><td><a href="https://github.com/ch0ppy35/pyTed">ch0ppy35/pyTed</a></td><td><a href="https://github.com/ch0ppy35/pyTed/pull/33">#33</a></td><td>Billing</td><td><time datetime="2020-01-31">2020-01-31</time></td></tr>
<tr data-project="ch0ppy35/pyTed" data-number="31"><td><a href="https://github.com/ch0ppy35/pyTed">ch0ppy35/pyTed</a></td><td><a href="https://github.com/ch0ppy35/pyTed/pull/31">#31</a></td><td>Qol</td><td><time datetime="2020-01-28">2020-01-28</time></td></tr>
<tr data-project="ch0ppy35/pyTed" data-number="29"><td><a href="https://github.com/ch0ppy35/pyTed">ch0ppy35/pyTed</a></td><td><a href="https://github.com/ch0ppy35/pyTed/pull/29">#29</a></td><td>Gauge &amp; Misc</td><td><time datetime="2020-01-26">2020-01-26</time></td></tr>
<tr data-project="ch0ppy35/pyTed" data-number="20"><td><a href="https://github.com/ch0ppy35/pyTed">ch0ppy35/pyTed</a></td><td><a href="https://github.com/ch0ppy35/pyTed/pull/20">#20</a></td><td>Patch #002</td><td><time datetime="2020-01-25">2020-01-25</time></td></tr>
<tr data-project="ch0ppy35/pyTed" data-number="19"><td><a href="https://github.com/ch0ppy35/pyTed">ch0ppy35/pyTed</a></td><td><a href="https://github.com/ch0ppy35/pyTed/pull/19">#19</a></td><td>Misc</td><td><time datetime="2020-01-22">2020-01-22</time></td></tr>
<tr data-project="ch0ppy35/pyTed" data-number="18"><td><a href="https://github.com/ch0ppy35/pyTed">ch0ppy35/pyTed</a></td><td><a href="https://github.com/ch0ppy35/pyTed/pull/18">#18</a></td><td>Minorpatches</td><td><time datetime="2020-01-21">2020-01-21</time></td></tr>
<tr data-project="ch0ppy35/pyTed" data-number="9"><td><a href="https://github.com/ch0ppy35/pyTed">ch0ppy35/pyTed</a></td><td><a href="https://github.com/ch0ppy35/pyTed/pull/9">#9</a></td><td>Front end work &amp; clean up</td><td><time datetime="2020-01-17">2020-01-17</time></td></tr>
<tr data-project="ch0ppy35/pyTed" data-number="3"><td><a href="https://github.com/ch0ppy35/pyTed">ch0ppy35/pyTed</a></td><td><a href="https://github.com/ch0ppy35/pyTed/pull/3">#3</a></td><td>add query &amp; templates</td><td><time datetime="2020-01-16">2020-01-16</time></td></tr>
<tr data-project="ch0ppy35/pyTed" data-number="1"><td><a href="https://github.com/ch0ppy35/pyTed">ch0ppy35/pyTed</a></td><td><a href="https://github.com/ch0ppy35/pyTed/pull/1">#1</a></td><td>Converted to Flask app</td><td><time datetime="2020-01-14">2020-01-14</time></td></tr>
</tbody></table></div>
<div class="ledger-pages" hidden><output aria-live="polite"></output><button class="md-button" type="button">Previous</button><button class="md-button" type="button">Next</button></div>
<!-- /merged -->

### Waiting for review

<!-- open -->
<div class="ledger-scroll" role="region" aria-label="Open pull requests" tabindex="0"><table class="ledger"><thead><tr><th scope="col">Project</th><th scope="col">Pull request</th><th scope="col">Change</th><th scope="col">Opened</th></tr></thead><tbody>
<tr data-project="agittins/bermuda" data-number="910"><td><a href="https://github.com/agittins/bermuda">agittins/bermuda</a></td><td><a href="https://github.com/agittins/bermuda/pull/910">#910</a></td><td>fix: drop integration_blueprint placeholder attribution (jsonplaceholder URL)</td><td><time datetime="2026-12-02">2026-12-02</time></td></tr>
<tr data-project="albertogeniola/meross-homeassistant" data-number="611"><td><a href="https://github.com/albertogeniola/meross-homeassistant">albertogeniola/meross-homeassistant</a></td><td><a href="https://github.com/albertogeniola/meross-homeassistant/pull/611">#611</a></td><td>Migrate climate temperature properties to native_* (HA 2027.11 deprecation)</td><td><time datetime="2026-11-20">2026-11-20</time></td></tr>
</tbody></table></div>
<!-- /open -->

</section>

<section class="guide-block" id="projects" markdown>

## More of my own projects

These aren’t part of the count above.

<!-- projects -->
<ul class="shelf">
<li><a href="https://justbeanie.github.io/tonewatch/"><span class="bn-window"><img src="images/tonewatch.webp" alt="" loading="lazy" width="730" height="456"></span><strong>ToneWatch</strong><span>Listens for two-tone radio pages, records them and sends alerts.</span></a></li>
<li><a href="https://justbeanie.github.io/ha-addons/"><span class="bn-window"><img src="images/ha-addons.webp" alt="" loading="lazy" width="730" height="456"></span><strong>Home Assistant Apps</strong><span>Self-hosted apps for docs, ambient light, radio pages and building automation.</span></a></li>
<li><a href="https://justbeanie.github.io/hass-volcano-hybrid/"><span class="bn-window"><img src="images/volcano-hybrid.webp" alt="" loading="lazy" width="730" height="456"></span><strong>Volcano Hybrid</strong><span>Controls a Volcano Hybrid from Home Assistant over Bluetooth.</span></a></li>
<li><a href="https://justbeanie.github.io/beanies-skills/"><span class="bn-window"><img src="images/beanies-skills.webp" alt="" loading="lazy" width="730" height="456"></span><strong>Beanie&#x27;s Skills</strong><span>General ways of working for coding agents, written from scratch.</span></a></li>
</ul>
<!-- /projects -->

</section>

<section class="guide-block closing" markdown>

## Good to know

I had direct write access to `ch0ppy35/pyTed`, where all of the 2020 changes are. The two `hacs/default` changes add my own projects to the Home Assistant community store.

[See the data and the code](https://github.com/JustBeanie/oss-contributions).

</section>
