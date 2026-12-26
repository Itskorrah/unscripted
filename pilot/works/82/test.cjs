const assert=require('node:assert/strict')
const source=require('node:fs').readFileSync('row-ticket.html','utf8')
const plan=Function(source.split('<script>')[1].split('const form=')[0]+'return plan')()
let cases=0
for(let a=1;a<=50;a++)
for(let e=0;e<=Math.floor(a/2);e++){
  const n=a-2*e
  for(let b=a-Math.floor(n/2);b<=a+Math.max(0,n-1);b++)
  for(const m of [2,7,20]){
    let left=a,right=0,last=-1
    for(const row of plan(a,b,e,m)){
      let before=left,after=right
      for(const {op,count} of row.steps){
        if(op==='k'){left-=count;right+=count;continue}
        const inc=op==='M1'
        assert.equal(inc,b>a)
        assert(left>=e+(inc?1:2) && a-left>=e+(inc?1:0))
        assert.notEqual(left,last)
        last=left
        if(!inc)left-=2
        right++
      }
      assert(row.used>0 && row.used<=m)
      assert.equal(before-left,row.used)
      assert.equal(right-after,row.got)
      assert.equal(left,row.left)
      assert.equal(right,row.right)
    }
    assert.equal(left,0)
    assert.equal(right,b)
    cases++
  }
}
for(const args of [[10,3,0],[8,12,2],[8,8,5]])assert.throws(()=>plan(...args,6))
console.log(cases,'valid plans and 3 impossible plans passed')
