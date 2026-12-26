const assert=require("node:assert/strict")
class Element{
 constructor(){this.children=[]}
 set innerHTML(s){this.content=s;this.children=[]}
 append(el){this.children.push(el)}
 setAttribute(k,v){this[k]=v}
}
const elements={}
const document={createElement:()=>new Element(),getElementById:id=>elements[id]??=new Element()}
const source=require('fs').readFileSync('Parallax.html','utf8').split('<script>')[1].split('</script>')[0]
eval(source+`
function routes(w){
 if(w==='A')return [[w]]
 assert(moves(w).length)
 return moves(w).flatMap(v=>routes(v).map(p=>[w,...p]))
}
const paths=routes("PLANETS"), scores=[]
function pick(k,w){byId('controls').children[k].children.find(b=>b.textContent===w).onclick()}
pick(0,'PLANTS');pick(0,'PLANET');pick(1,'PLANES')
byId('undo').onclick()
assert.deepEqual(log,[[0,'PLANET']])
byId('undo').onclick()
assert.equal(log.length,0)
for(let a of paths)for(let b of paths){
 byId('reset').onclick()
 let score=0
 for(let i=1;i<=6;i++){
  pick(1,b[i]);pick(0,a[i])
  score+=a[i].length-[...a[i]].filter(c=>b[i].includes(c)).length
  assert.equal(byId('total').textContent,score+' / 7')
 }
 scores.push(score)
}
console.log(paths.length,scores.length,Math.max(...scores),scores.filter(x=>x===7).length)
assert.equal(Math.max(...scores),7)
byId('reset').onclick()
const guide=['PLANTS PANTS ANTS ANT AT A','PLANES PLANE PANE PAN AN A'].map(s=>s.split(' '))
for(let j=0;j<6;j++)for(let k=0;k<2;k++)pick(k,guide[k][j])
assert(byId("controls").content.includes('whole sky'))
console.log(byId('prompt').textContent)
`)
