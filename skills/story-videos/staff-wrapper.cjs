// drive.cjs scenario that runs <STORY_VIDEO_DIR>/scenario.cjs with narration helpers added to its ctx:
// say(id, action?, pad?) and w(ms), as in browser.cjs. record.sh passes this to drive.cjs.
const path = require('path')
const dir = process.env.STORY_VIDEO_DIR
const scenario = require(path.join(dir, 'scenario.cjs'))
module.exports = async (page, ctx) => {
  const n = require('./narrate.cjs')(dir)
  await scenario(page, { ...ctx, dir, say: (id, action, pad) => n.say(page, id, action, pad), w: (ms) => page.waitForTimeout(ms) })
  const unused = n.unused(); if (unused.length) console.log('lines never said:', unused.join(', '))
}
