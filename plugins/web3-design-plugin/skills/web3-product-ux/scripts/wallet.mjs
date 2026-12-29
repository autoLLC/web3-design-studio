// Teaching model for one intent. No wallet, network, persistence or signing.
// Each id identifies an immutable reviewed packet. A new packet needs a fresh id.
export const initial = Object.freeze({ phase: 'idle', id: null, attempts: 0 })
const closed = ['idle', 'declined', 'invalidated', 'failed', 'settled']
const watching = ['submitted', 'unknown', 'confirmed']

export function step(s, event) {
  const set = phase => ({ ...s, phase })
  if (!event?.id || typeof event.id !== 'string') return s
  if (event.kind === 'review') {
    if (!closed.includes(s.phase) || event.id === s.id || event.valid !== true) return s
    return { ...s, id: event.id, phase: 'review' }
  }
  if (s.id !== event.id || closed.includes(s.phase)) return s
  if (s.phase === 'review') {
    if (event.kind === 'change' || event.kind === 'expire') return set('invalidated')
    if (event.kind === 'confirm') return event.valid === true
      ? { ...set('awaitingWallet'), attempts: s.attempts + 1 } : set('invalidated')
  }
  if (s.phase === 'awaitingWallet') {
    if (event.kind === 'decline' && event.neverSubmitted === true) return set('declined')
    if (event.kind === 'broadcast') return set('submitted')
    if (['change', 'expire', 'timeout', 'decline'].includes(event.kind)) return set('unknown')
  }
  if (watching.includes(s.phase)) {
    if (event.kind === 'timeout' && s.phase !== 'confirmed') return set('unknown')
    if (event.kind === 'verifiedFailure') return set('failed')
    if (event.kind === 'confirmed') return set('confirmed')
    if (event.kind === 'finalized' && event.reconciled === true) return set('settled')
  }
  return s
}
