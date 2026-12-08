// Guest shop scenario (mode 'browser'): no login, frontend.trybe.test.
module.exports = async (page, { say, w }) => {
  await page.goto('https://frontend.trybe.test/offerings/package/<id>', { waitUntil: 'networkidle' })
  await page.getByRole('button', { name: 'Accept all' }).click().catch(() => {})
  await w(500)
  await say('intro')
  await say('pick', async () => {
    await page.getByRole('button', { name: /^15:00/ }).hover(); await w(1500)
    await page.getByRole('button', { name: /^15:00/ }).click()
  })
  await say('outro', null, 1500)
}
module.exports.mode = 'browser'
