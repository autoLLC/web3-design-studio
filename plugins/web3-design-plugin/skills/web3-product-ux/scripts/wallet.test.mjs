import test from 'node:test'
import assert from 'node:assert/strict'
import { initial, step } from './wallet.mjs'
const ev = (kind, overrides = {}) => ({ kind, id: 'A', ...overrides })
const review = step(initial, ev('review', { valid: true }))
const submit = ev('confirm', { valid: true })
const pending = step(review, submit)
test('a changed review cannot proceed', () => {
  for (const change of ['change','expire']) {
    assert.equal(step(step(review, ev(change)), submit).phase, 'invalidated')
  }
  assert.equal(step(review, ev('confirm')).phase, 'invalidated')
  assert.equal(step(initial, submit).phase, 'idle')
})
test('duplicate, timeout, reload, stale response, recovery', () => {
  assert.equal(step(pending, submit).attempts, 1)
  const unknown = step(pending, ev('timeout'))
  const restored = JSON.parse(JSON.stringify(unknown))
  assert.equal(step(restored, ev('review', { valid: true, id: 'B' })).phase, 'unknown')
  assert.equal(step(restored, ev('verifiedFailure', { id: 'B' })).phase, 'unknown')
  assert.equal(step(restored, ev('finalized')).phase, 'unknown')
  const confirmed = step(restored, ev('confirmed'))
  assert.equal(step(confirmed, ev('timeout')).phase, 'confirmed')
  const final = step(confirmed, ev('finalized', { reconciled: true }))
  assert.equal(final.phase, 'settled')
  assert.equal(step(final, submit).attempts, 1)
})
test('distinguish refusal, unknown, submitted and failed', () => {
  assert.equal(step(pending, ev('decline', { neverSubmitted: true })).phase, 'declined')
  assert.equal(step(pending, ev('decline')).phase, 'unknown')
  const sent = step(pending, ev('broadcast'))
  assert.equal(sent.phase, 'submitted')
  assert.equal(step(sent, ev('change')).phase, 'submitted')
  assert.equal(step(sent, ev('verifiedFailure')).phase, 'failed')
})
