const fs=require('fs'), assert=require('assert')
const html=fs.readFileSync(__dirname+'/selvedge.html','utf8')
class Element {
 constructor(){this.children=[];this.classList=new Set;this.classList.remove=this.classList.delete;this.className=''}
 append(x){this.children.push(x)}
 prepend(x){this.children.unshift(x)}
 replaceChildren(){this.children=[]}
 querySelector(){return new Element()}
 focus(){}
 setAttribute(){}
 getBoundingClientRect(){return {}}
}
const ids=Object.fromEntries([...html.matchAll(/id="(\w+)"/g)].map(m=>[m[1],new Element()]))
const document={createElement:()=>new Element(),getElementById:id=>ids[id],addEventListener:(key,f)=>document[key]=f}
eval(html.split('<script>')[1].split('</script>')[0])
const cue=()=>ids.cue.children.map(x=>x.textContent)
const submit=()=>ids.setup.onsubmit({preventDefault(){}})
console.log(cue())
ids.next.onclick()
ids.edit.onclick()
for(const bad of ['#\n..','@','',' ', '#'.repeat(121), '#\n'.repeat(201)]){
 ids.pattern.value=bad
 ids.problem.textContent=''
 submit()
 assert(ids.problem.textContent)
}
ids.cancel.onclick()
assert(cue()[0].startsWith('Row 2'))
for(const edge of [0,1]) for(const turn of [0,1]){
 ids.edit.onclick()
 ids.pattern.value='##.\n#..'
 ids.edge.selectedIndex=edge
 ids.turn.selectedIndex=turn
 submit()
 for(const y of [0,1]){
  const left=y&&!turn?1-edge:edge
  const expected=[[y+1,'Pine'],[2-y,'Cream']]
  if(!left)expected.reverse()
  let count=0
  for(const [n,yarn] of expected){
   count+=n
   console.log(cue().join(' | '))
   assert.equal(cue()[1],n+' × '+yarn)
   assert(cue()[2].startsWith('Count '+count+' of 3'))
   const current=ids.rows.children[1-y].children.slice(1)
   const actual=current.map(e=>e.classList.has('here'))
   assert.deepEqual(actual,current.map(e=>!!e.className===(yarn==='Pine')))
   document.keydown({key:'ArrowRight',preventDefault(){}})
  }
 }
 assert(cue()[1].includes('6 stitches'))
 ids.back.onclick()
 ids.rows.children[1].children[0].onclick()
 assert(ids.back.disabled)
}
