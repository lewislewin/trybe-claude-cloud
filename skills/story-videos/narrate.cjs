// Paces a scenario to its narration. say(page, id, action, pad) logs when line `id` starts, runs the
// action while the line plays, then waits out the rest of the line (+ pad ms). The timeline goes to
// <dir>/timeline.json, which mux.sh uses to lay each line's audio at the right moment.
const fs = require('fs'), path = require('path')
module.exports = (dir) => {
  const durs = JSON.parse(fs.readFileSync(path.join(dir, 'durations.json')))
  const t0 = Date.now()
  const timeline = []
  return {
    async say(page, id, action, pad = 500) {
      if (!(id in durs)) throw new Error(`script.json has no line "${id}"`)
      const start = Date.now()
      timeline.push({ id, at: (start - t0) / 1000 })
      fs.writeFileSync(path.join(dir, 'timeline.json'), JSON.stringify(timeline, null, 1))
      if (action) await action()
      const left = durs[id] * 1000 + pad - (Date.now() - start)
      if (left > 0) await page.waitForTimeout(left)
    },
    unused() { return Object.keys(durs).filter((id) => !timeline.some((t) => t.id === id)) },
  }
}
