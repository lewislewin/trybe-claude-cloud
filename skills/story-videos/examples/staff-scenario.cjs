// Staff app scenario (mode 'staff'): record.sh logs in through drive.cjs, then calls this.
// page.goto paths are relative to the app URL. Every line in script.json should be said once, in order.
module.exports = async (page, { say, w }) => {
  await page.goto('/settings/offerings/package-types/<id>/pricing', { waitUntil: 'networkidle' })
  await w(1500) // let the page settle before the first line: mux.sh trims the lead-in
  await say('intro')
  await say('rules', async () => { await page.getByText('£120.00').first().hover() })
  await say('toggle', async () => {
    await w(2000)
    await page.getByText('Use yield pricing for this package').click()
  })
  await say('outro', null, 1200) // longer pad on the last line so it isn't clipped
}
module.exports.mode = 'staff'
module.exports.email = 'lewis@try.be'
