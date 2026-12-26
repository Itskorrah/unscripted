// Exercise two sets of controls with a small stand-in for the DOM. No layout engine.
const assert = require('node:assert/strict')
const fs = require('node:fs')
const path = require('node:path')

class Element {
  children = []
  style = {}
  classList = { toggle() {}, add() {} }
  append(...nodes) { this.children.push(...nodes) }
  replaceChildren(...nodes) { this.children = nodes }
  get firstChild() { return this.children[0] }
  setAttribute(name, value) { this[name] = value }
  querySelector() { return new Element() }
  focus() {}
  click() { if (!this.disabled) this.onclick() }
  showModal() { this.open = true }
}

function open(file) {
  const html = fs.readFileSync(path.join(__dirname, 'works', file), 'utf8')
  const elements = Object.fromEntries([...html.matchAll(/id="(\w+)"/g)].map(([,id]) => [id, new Element()]))
  const document = {
    createElement: () => new Element(),
    getElementById: id => elements[id],
    querySelector: () => new Element()
  }
  const code = html.split('<script>')[1].split('</script>')[0]
  Function('document', 'innerWidth', code)(document, 1000)
  return elements
}

const court = open('25/lemon.html')
const plant = beds => beds.forEach(i => court.court.children[i].click())
const long = [0, 1, 4, 6], short = [0, 1, 6, 10]
for (const [first, second] of [[long, short], [short, long]]) {
  plant(first)
  court.clear.click()
  plant(first.map(i => i+1))
  assert.match(court.feedback.textContent, /first plan again/)
  court.clear.click()
  plant(second)
  assert.equal(court.plans.children.length, 2)
  court.plans.children[first === short ? 0 : 1].click()
  assert.match(court.letter.innerHTML, /Try the other court/)
  court.plans.children[first === long ? 0 : 1].click()
  assert.match(court.letter.innerHTML, /After the firing/)
  court.reset.click()
  assert.equal(court.plans.children.length, 0)
}
console.log('25  both orders, duplicate, wrong choice, recovery and reset passed')

const desk = open('61/Small-Hours.html')
desk.shelf.firstChild.click()
desk.send.click()
assert.match(desk.message.textContent, /another traveller/)
for (const item of [2, 4, 0, 1, 3]) {
  desk.shelf.children[item].click()
  desk.send.click()
  desk.send.click()
}
assert.equal(desk.morning.open, true)
assert.equal(desk.count.textContent, '5 of 5 returned')
desk.reset.click()
assert.equal(desk.count.textContent, '0 of 5 returned')
console.log('61  wrong choice, five returns, ending and reset passed')
