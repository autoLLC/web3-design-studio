// Offline display adapter for one verified, immutable feed. All amounts in integer ticks.
// Each call builds a single aligned snapshot. Ignore old fetch generations at the caller.
function requireValue(ok, problem) {
  if (!ok) throw new RangeError(problem)
}
const uint = n => Number.isSafeInteger(n) && n >= 0
const label = s => typeof s === 'string' && !!s.trim()
const ticks = s => typeof s === 'string' && /^(0|[1-9][0-9]{0,77})$/.test(s)

export function series({key, start, end, period, asOf, now, maxAge, trades}) {
  requireValue(label(key) && Array.isArray(trades), 'missing feed')
  requireValue([start, end, period, asOf, now, maxAge].every(uint) &&
    period > 0 && end > start && start % period === 0 && end % period === 0 &&
    end <= asOf && asOf <= now && now <= 8640000000000000, 'invalid clock or window')
  const count = (end - start) / period
  requireValue(count <= 10000, 'too many periods')
  const byId = new Map()
  const byOrder = new Set()
  for (const t of trades) {
    requireValue(t && t.key === key && label(t.id) && uint(t.time) &&
      t.time <= asOf && uint(t.order) && ticks(t.price) && ticks(t.size), 'invalid trade or feed')
    const prior = byId.get(t.id)
    if (prior) {
      requireValue(['time','order','price','size'].every(k => prior[k] === t[k]),
        'conflicting repeat requires reconciliation')
      continue
    }
    const orderKey = t.time + '/' + t.order
    requireValue(!byOrder.has(orderKey), 'ambiguous order')
    byOrder.add(orderKey)
    byId.set(t.id, t)
  }
  const slots = Array.from({length: count}, (_, i) => ({
    date: new Date(start + i * period).toISOString(), candle: null
  }))
  const sorted = [...byId.values()].sort((a,b) => a.time - b.time || a.order - b.order)
  for (const {time, price, size} of sorted) {
    if (time < start || time >= end) continue
    const slot = slots[Math.floor((time - start) / period)]
    const p = BigInt(price)
    const c = slot.candle ??= {open:p, high:p, low:p, close:p, volume:0n, count:0}
    if (p > c.high) c.high = p
    if (p < c.low) c.low = p
    c.close = p
    c.volume += BigInt(size)
    c.count++
  }
  // Refuse a compressed time axis or silently rounded prices. Keep slots for the exact table.
  const gap = slots.some(s => !s.candle)
  const unsafe = slots.some(s => s.candle && s.candle.high > BigInt(Number.MAX_SAFE_INTEGER))
  const plot = gap || unsafe ? null : slots.map(({date, candle:c}) => ({
    date, open:Number(c.open), high:Number(c.high), low:Number(c.low), close:Number(c.close)
  }))
  return {key, asOf, stale:now - asOf > maxAge, slots, gap, unsafe, plot}
}
