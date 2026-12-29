function measureLayout({ primary, rows, rail } = {}) {
  if (typeof primary !== "string" || !primary.trim()) throw Error("Provide a primary CSS selector")
  const w = document.documentElement.clientWidth
  const h = document.documentElement.clientHeight
  const n = value => Math.round(value * 10) / 10
  function inspect(el) {
    if (!el) return null
    const b = el.getBoundingClientRect(), style = getComputedStyle(el)
    const occupiesSpace = b.width > 0 && b.height > 0 && style.visibility === "visible" && Number(style.opacity) > 0
    const inside = occupiesSpace && b.left >= 0 && b.top >= 0 && b.right <= w && b.bottom <= h
    const hit = document.elementFromPoint(b.left + b.width / 2, b.top + b.height / 2)
    return {
      x: n(b.x), y: n(b.y), width: n(b.width), height: n(b.height), widthShare: w ? n(b.width / w * 100) : null,
      position: style.position, fontSize: style.fontSize, lineHeight: style.lineHeight,
      boxInsideViewport: inside, centerHit: !!hit && el.contains(hit)
    }
  }
  const target = document.querySelector(primary)
  if (!target) throw Error("Primary selector has no match")
  const found = rows ? document.querySelectorAll(rows) : []
  const sample = Array.from(found).slice(0, 300).map(inspect)
  return {
    viewport: { width: w, height: h, pixelRatio: devicePixelRatio, scrollY: n(scrollY) },
    excessWidth: Math.max(0, document.documentElement.scrollWidth - w),
    primary: inspect(target), primaryMatches: document.querySelectorAll(primary).length,
    rail: rail ? inspect(document.querySelector(rail)) : null,
    rows: { total: found.length, sampled: sample.length,
      boxesInside: sample.filter(v => v.boxInsideViewport).length,
      centersHit: sample.filter(v => v.centerHit).length, first: sample[0] || null }
  }
}
