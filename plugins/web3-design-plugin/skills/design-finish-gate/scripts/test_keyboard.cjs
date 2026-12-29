// Synthetic browser regression. No URL input, wallet, saved profile or external requests.
const assert = require('node:assert/strict')
const { chromium } = require('playwright')

const fixture = `<!doctype html>
<html lang="en"><title>Offline demo</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<style>button {min-height:44px} dialog {max-width:75%}</style>
<main><h1>Demo only</h1>
<button id="openReview">Review receipt</button>
<button id="switchAccount">Switch account</button>
<output id="report">A ready</output>
<dialog aria-label="Review receipt"><button id="deny">Decline</button>
<button id="read">Load demo</button></dialog></main>
<script>
  const get = id => document.getElementById(id)
  const box = document.querySelector('dialog')
  const show = text => get('report').textContent = text
  let request = 0, current = 'A'
  get('openReview').onclick = () => box.showModal()
  get('deny').onclick = () => { box.close(); show('Declined') }
  get('read').onclick = () => {
    box.close()
    const ticket = ++request, owner = current
    show(owner + ' pending')
    window.completeDemo = () => {
      if (ticket === request) show(owner + ' received')
    }
  }
  get('switchAccount').onclick = () => {
    request++
    current = current === 'A' ? 'B' : 'A'
    show(current + ' ready')
  }
</script></html>`

async function exercise(browser, width) {
  const page = await browser.newPage({
    viewport: { width, height: 680 }, hasTouch: width < 500,
    reducedMotion: 'reduce', offline: true, serviceWorkers: 'block'
  })
  const errors = []
  page.on('pageerror', error => errors.push(error.name))
  page.on('request', () => errors.push('unexpected request'))
  const keys = async (...list) => {
    for (const key of list) await page.keyboard.press(key)
  }
  const check = async (focus, text) => {
    assert.equal(await page.evaluate(() => document.activeElement.id), focus)
    assert.equal(await page.locator('output').innerText(), text)
    assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth))
  }
  await page.setContent(fixture)
  await keys('Tab', 'Enter')
  await check('deny', 'A ready')
  await keys('Escape')
  await check('openReview', 'A ready')
  await keys('Enter', 'Enter')
  await check('openReview', 'Declined')
  await keys('Enter', 'Tab', 'Space')
  await check('openReview', 'A pending')
  await keys('Tab', 'Enter')
  await page.evaluate(() => window.completeDemo())
  await check('switchAccount', 'B ready')
  await keys('Shift+Tab', 'Enter', 'Tab', 'Enter')
  await page.evaluate(() => window.completeDemo())
  await check('openReview', 'B received')
  if (width < 500) {
    await page.getByRole('button', { name: 'Switch account' }).tap()
    assert.equal(await page.locator('output').innerText(), 'A ready')
  }
  assert.deepEqual(errors, [])
  await page.close()
  console.log('Offline demo passed at', width)
}

async function main() {
  const browser = await chromium.launch(process.argv.includes('--chrome') ? { channel: 'chrome' } : {})
  try {
    for (const width of [320, 1280]) await exercise(browser, width)
  } finally {
    await browser.close()
  }
}

main().catch(error => { console.error(error.message); process.exitCode = 1 })
