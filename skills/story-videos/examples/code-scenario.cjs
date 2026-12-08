// Code walkthrough (mode 'browser'): build the pages first with code-pages.py from pages.json.
module.exports = async (page, { say, w, go, focus }) => {
  await go('overview')
  await say('intro', async () => { await w(6000); await page.mouse.move(900, 400); await page.mouse.wheel(0, 300) })
  await go('gate')
  await say('gate', () => focus('public function applies', '    }'))
  await say('outro', async () => { await page.evaluate(() => undim()) }, 1500)
}
module.exports.mode = 'browser'
