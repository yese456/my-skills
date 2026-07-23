# Interaction Logic（模块间交互逻辑）

Standard interactions for the proposal page. The `proposal-template.html` ships scrollspy + smooth scroll + demo pop-out out of the box. Add the others only when the config enables the related module.

## 1. Anchor scrollspy nav (always on when nav.enabled)

Highlights the nav item for the zone currently in view; clicking scrolls smoothly.

```js
const navLinks = [...document.querySelectorAll('.nav a')];
const zones = navLinks.map(a => document.querySelector(a.getAttribute('href')));
const obs = new IntersectionObserver((entries) => {
  entries.forEach(e => {
    if (e.isIntersecting) {
      const id = '#' + e.target.id;
      navLinks.forEach(a => a.classList.toggle('active', a.getAttribute('href') === id));
    }
  });
}, { rootMargin: '-45% 0px -50% 0px' });
zones.forEach(z => z && obs.observe(z));

// smooth scroll (CSS scroll-behavior:smooth also works)
navLinks.forEach(a => a.addEventListener('click', e => {
  e.preventDefault();
  document.querySelector(a.getAttribute('href'))
    ?.scrollIntoView({ behavior: 'smooth', block: 'start' });
  history.replaceState(null, '', a.getAttribute('href'));
}));
```

## 2. Tab switch (multi-flow / multi-version content)

Used when one sub-block holds several variants (e.g. multiple business flows, or 按客户/按模块 报价维度).

```html
<div class="tabs" data-tabs>
  <button class="tab active" data-tab="by-client">按客户</button>
  <button class="tab" data-tab="by-module">按模块</button>
</div>
<div class="tab-panel active" data-panel="by-client">{{...}}</div>
<div class="tab-panel" data-panel="by-module">{{...}}</div>
```
```js
document.querySelectorAll('[data-tabs]').forEach(group => {
  group.querySelectorAll('.tab').forEach(btn => btn.addEventListener('click', () => {
    const key = btn.dataset.tab;
    group.querySelectorAll('.tab').forEach(b => b.classList.toggle('active', b === btn));
    document.querySelectorAll(`[data-panel="${key}"]`)
      .forEach(p => p.classList.toggle('active', p.dataset.panel === key));
  }));
});
```

## 3. Accordion (FAQ / 详情)

Pure-CSS version (no JS) using `<details>`; for animated version, toggle a `.open` class.

```html
<details class="acc"><summary>{{问题1}}</summary><div class="acc-body">{{答案1}}</div></details>
<details class="acc"><summary>{{问题2}}</summary><div class="acc-body">{{答案2}}</div></details>
```

## 4. Demo pop-out

Each `demos[]` entry is an anchor; when `blank`, open in new tab. Localized demos use relative paths.

```html
<a class="btn-demo" href="{{demos[0].url}}" target="_blank" rel="noopener">{{demos[0].label}}</a>
```

## 5. Copy / Export (报价单导出)

Optional button to copy the pricing table as Markdown or export the current zone as image. Keep dependency-free.

```js
document.querySelector('[data-copy="pricing"]')?.addEventListener('click', () => {
  const md = tableToMarkdown(document.querySelector('#zone-pricing table'));
  navigator.clipboard.writeText(md);
});
```

## 6. Print / Export PDF

A print stylesheet hides nav/header chrome and expands all accordions for clean printing.

```css
@media print {
  .nav, .site-header .btn-demo { display: none; }
  .zone-section { break-inside: avoid; }
  details.acc > summary { list-style: none; }
  details.acc > .acc-body { display: block !important; }
}
```

## 7. Review mode (演示/评审注释)

When `review_mode.enabled`, a top-right toggle adds `.review-on` to `<body>`; CSS then outlines key regions and shows `data-review` annotation callouts (title / filter / primary action / table / status / dialog).

```html
<button class="review-toggle" data-review-toggle>演示模式</button>
```
```js
document.querySelector('[data-review-toggle]')?.addEventListener('click', () =>
  document.body.classList.toggle('review-on'));
```
```css
body.review-on .zone-section { outline: 2px dashed var(--el-color-primary); }
body.review-on [data-review]::after {
  content: attr(data-review); position: absolute; /* 中文注释气泡 */
}
```

## Interaction dependency map

| Interaction | Triggered by config | Default in template |
|---|---|---|
| scrollspy + smooth scroll | `nav.enabled` | ✅ |
| demo pop-out | `demos[]` non-empty | ✅ |
| tab switch | module has multi-variant data | ➕ add on demand |
| accordion | `appendix.faq` / long details | ➕ (CSS `<details>`) |
| copy/export | `zones.pricing` | ➕ optional |
| print | always available | ✅ (print CSS) |
| review mode | `review_mode.enabled` | ➕ optional |
