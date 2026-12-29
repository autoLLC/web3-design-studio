import test from 'node:test'
import assert from 'node:assert/strict'
import {series} from './series.mjs'

const options = { key:'feed', start:0, end:120, period:60, asOf:125, now:145, maxAge:20 }
const trade = (id, time, price, order=0) => ({ key:'feed', id, time, price, order, size:'9007199254740993' })
const a = trade('a',0,'3'), b = trade('b',0,'2',1), c = trade('c',59,'5')
const d = trade('d',60,'0'), e = trade('e',120,'9')
const build = (trades, extra = {}) => series({...options,trades,...extra})

test('out of order, repeat, same millisecond, exact volume, half-open window', () => {
  const r = build([b,d,c,e,a,{...b}])
  assert.deepEqual(r.slots[0].candle, {open:3n, high:5n, low:2n, close:5n, count:3, volume:27021597764222979n})
  assert.deepEqual(r.plot[1], {date:'1970-01-01T00:00:00.060Z', open:0, high:0, low:0, close:0})
  assert.equal(r.stale, false)
  assert.equal(build([a,d],{now:146}).stale, true)
})
test('missing periods are neither zero nor an interpolated bar', () => {
  const r = build([a])
  assert.equal(r.plot,null)
  assert.equal(r.gap,true)
  assert.equal(r.slots[1].candle,null)
  assert.equal(build([]).slots.length,2)
})
test('reject collisions, invalid values, unknown assets and clock errors', () => {
  for (const event of [{...a,price:'4'}, {...a,id:'another'}, {...d,key:'other'},
    {...d,price:'1.0'}, {...d,size:'-5'}, {...d,time:126}, null]) {
    assert.throws(() => build([a,event]), RangeError)
  }
  for (const o of [{period:0},{start:1},{now:120},{end:180},{period:1,end:10001,now:10001,asOf:10001}]) {
    assert.throws(() => build([],o), RangeError)
  }
})
test('exact table survives unsafe plot values', () => {
  const r = build([trade('big',0,'9007199254740993'),d])
  assert.equal(r.plot,null)
  assert.equal(r.unsafe,true)
  assert.equal(r.slots[0].candle.high,9007199254740993n)
})
