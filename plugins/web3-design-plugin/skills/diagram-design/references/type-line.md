> Portable edition. Use python -B scripts/self_check.py --offline FILE and python -B scripts/verify_geometry.py FILE from the skill directory. Upstream-only checks are explanatory. Verify those properties visually and manually. Do not invoke or install those tools.

# Line Chart

**Best for:** continuous trends over time or a sequential index — signups over weeks, revenue by month, latency over releases. Use when the direction and rate of change between points is the primary message.

## Layout conventions

- **Plot area margins:** left 80px, bottom 60px, top 40px, right 40px — inside `0 0 1000 500` viewBox.
- **Points:** 4–12 data points. Fewer → consider a summary stat; more → aggregate into periods.
- **X-axis:** evenly spaced time/index labels below the plot. Use the `arrow-label` role at 8px, centered on each point x.
- **Y-axis gridlines:** 4–6 horizontals at regular intervals. Same faint treatment as bar chart.
- **Lines:** `<polyline>` with `fill="none"`. Focal series `stroke-width="1.8"`, others `"1.2"`.
- **Vertex dots:** only on the focal series (`r=4`, filled). Other series: line only.
- **Area fill (optional):** `<polygon>` closing back to `y=420` (x-axis baseline) at 0.08 opacity. Use for the focal series only when the area meaning is important.
- **Multi-series:** up to 5 series. Focal = `accent`. Others = `series-1`, `series-2`, `series-3`, `series-4` from style-guide.md. Apply series palette in order — don't skip.
- **Legend:** horizontal strip at the bottom. Swatch = 16×8px rect with the series fill/stroke. One entry per series.

### Polyline pattern

```svg
<!-- Focal series -->
<polyline points="x0,y0 x1,y1 x2,y2 ..."
          fill="none" stroke="{accent}" stroke-width="1.8" stroke-linejoin="round"/>
<!-- Dots at each point (focal only) -->
<circle cx="x0" cy="y0" r="4" fill="{accent}"/>

<!-- Non-focal series -->
<polyline points="x0,y0 x1,y1 ..."
          fill="none" stroke="{series-1}" stroke-width="1.2" stroke-linejoin="round"/>
Check the diagram with the two local validators above and inspect these properties manually.svg
<!-- State captions: data-axis names the axis, data-state binds the text -->
<text data-axis="from" data-state="BEFORE" x="320" y="440" fill="{muted}" font-size="9" font-family="{eyebrow}" letter-spacing="0.14em" text-anchor="middle">BEFORE</text>
<text data-axis="to" data-state="AFTER" x="680" y="440" fill="{muted}" font-size="9" font-family="{eyebrow}" letter-spacing="0.14em" text-anchor="middle">AFTER</text>

<!-- A series: the line declares its two values, and each of its four labels
     declares which series and which end it belongs to -->
<line data-series="Recommender" data-from="238" data-to="431"
      x1="320" y1="303.5" x2="680" y2="140.5" stroke="{accent}" stroke-width="2.4"/>
<circle cx="320" cy="303.5" r="4" fill="{accent}"/>
<circle cx="680" cy="140.5" r="4" fill="{accent}"/>
<text data-series="Recommender" data-end="from" data-role="name" x="272" y="307" fill="{ink}" font-size="11" font-weight="600" font-family="{node-name}" text-anchor="end">Recommender</text>
<text data-series="Recommender" data-end="from" x="304" y="307" fill="{muted}" font-size="9" font-family="{sublabel}" text-anchor="end">238</text>
<text data-series="Recommender" data-end="to" x="696" y="144" fill="{muted}" font-size="9" font-family="{sublabel}">431</text>
<text data-series="Recommender" data-end="to" data-role="name" x="728" y="144" fill="{ink}" font-size="11" font-weight="600" font-family="{node-name}">Recommender</text>
Check the diagram with the two local validators above and inspect these properties manually.svg
<line data-ridge="checkout-api" data-role="baseline" x1="320" y1="320" x2="680" y2="320" stroke="{ink @ 0.25}" stroke-width="1"/>
<path data-ridge="checkout-api" data-baseline="320" data-bins="0,1,6,17,21,14,8,6,7,9,7,4,0" d="M320,320 L350,317.6 L380,305.6 L410,279.2 L440,269.6 L470,286.4 L500,300.8 L530,305.6 L560,303.2 L590,298.4 L620,303.2 L650,310.4 L680,320 Z" fill="{accent @ 0.16}" stroke="{accent}" stroke-width="2.4" stroke-linejoin="round"/>
<text data-ridge="checkout-api" data-role="name" x="304" y="323.5" fill="{ink}" font-size="11" font-weight="600" font-family="{node-name}" text-anchor="end">checkout-api</text>
<text data-ridge="checkout-api" data-role="range" x="696" y="323.5" fill="{muted}" font-size="9" font-family="{sublabel}">40–440 ms</text>
<text data-tick="2" data-bin="240" x="500" y="400" fill="{muted}" font-size="9" font-family="{eyebrow}" letter-spacing="0.14em" text-anchor="middle">240</text>
Check the diagram with the two local validators above and inspect these properties manually.svg
<!-- A layer: closed region, top boundary left-to-right, then bottom back.
     Absolute M/C/L/Z only; on-curve vertices at every period column. -->
<path data-layer="Docs" data-values="8,9,7,6,0,0,5,7,8,8,9,9"
      d="M 80 297.5 C … L 960 403.8 C … Z"
      fill="{ink @ 0.30}" stroke="{paper}" stroke-width="1"/>

<!-- Period captions: data-index places the column, data-period binds the text -->
<text data-period="W05" data-index="4" x="400" y="440" fill="{muted}" font-size="8" font-family="{arrow-label}" letter-spacing="0.08em" text-anchor="middle">W05</text>

<!-- Legend entries: data-total binds the printed per-layer total. The family is the
     node-name family at regular weight; swap in the active skin's sans stack. -->
<text data-layer="Docs" data-total="76" x="808" y="496" fill="{muted}" font-size="8.5" font-family="'Geist', sans-serif">Docs · 76 min · paused</text>
Check the diagram with the two local validators above and inspect these properties manually.svg
<path data-series="legacy-http" data-ranks="1,2,4,6" d="M320,88 L440,144 L560,256 L680,368" fill="none" stroke="{accent}" stroke-width="2.4"/>
<text data-series="legacy-http" data-end="first" data-role="name" x="272" y="91.5" fill="{ink}" font-size="11" font-weight="600" font-family="{node-name}" text-anchor="end">legacy-http</text>
<text data-series="legacy-http" data-end="first" data-role="rank" x="304" y="91.5" fill="{muted}" font-size="9" font-family="{sublabel}" text-anchor="end">#1</text>
<text data-axis="0" data-state="Q1" x="320" y="416" fill="{muted}" font-size="9" font-family="{eyebrow}" letter-spacing="0.14em" text-anchor="middle">Q1</text>
```

`data-ranks` is the basis of every geometric check, so a series whose labels go missing stays in the verified set and the missing label is itself reported. `upstream-only verify-bump` covers the grid, the permutations, the segments, the dots, the focus pairing, the label bindings, label placement on both axes and the captions; `upstream-only test-verify-bump` proves each check in both polarities. The gutter x is read off the figure — every label sharing an end and a role must agree on one column — so a resized plot needs no constant changed here.

## Examples

- `assets/example-line.html` — minimal light
- `assets/example-line-dark.html` — minimal dark
- `assets/example-line-full.html` — full editorial
- `assets/example-slopegraph.html` — slopegraph, minimal light
- `assets/example-slopegraph-dark.html` — slopegraph, minimal dark
- `assets/example-slopegraph-full.html` — slopegraph, full editorial
- `assets/example-ridgeline.html` — ridgeline, minimal light
- `assets/example-ridgeline-dark.html` — ridgeline, minimal dark
- `assets/example-ridgeline-full.html` — ridgeline, full editorial
- `assets/example-streamgraph.html` — streamgraph, minimal light
- `assets/example-streamgraph-dark.html` — streamgraph, minimal dark
- `assets/example-streamgraph-full.html` — streamgraph, full editorial
- `assets/example-bump.html` — bump chart, minimal light
- `assets/example-bump-dark.html` — bump chart, minimal dark
- `assets/example-bump-full.html` — bump chart, full editorial
