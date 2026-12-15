// node tools/ms_check.js  — Мат. сауаттылық базасын тексеру (ашық .js файлдар керек: tools/crypt.py unlock)
const fs=require('fs');global.window=global;
const W=fs.readFileSync(__dirname+'/../data/ms/sweeks.js','utf8');eval(W);
let bad=0,tot=0;const seen=new Map();
for(const wk of SWEEKS){
  const f=__dirname+`/../data/ms/s${String(wk.n).padStart(2,'0')}.js`; eval(fs.readFileSync(f,'utf8'));
  const it=QBANK['s'+wk.n].items; const c={A:0,B:0,C:0}; const pos=[0,0,0,0];
  for(const q of it){tot++;c[q.l]++;pos[q.a]++;
    const err=[];
    if(!q.q||q.q.length<8)err.push('q');
    if(!Array.isArray(q.o)||q.o.length!==4)err.push('o4');
    else if(new Set(q.o.map(s=>s.replace(/\s/g,''))).size!==4)err.push('dupopt');
    if(!(q.a>=0&&q.a<4))err.push('a');
    if(!q.e)err.push('e');
    if(q.n&&q.n.length!==4)err.push('n');
    if(q.n&&q.n[q.a])err.push('n-correct');
    const k=q.q+'|'+[...q.o].sort().join('|')+'|'+(q.tbl?JSON.stringify(q.tbl):'')+(q.img?q.img[0].slice(-60):'');
    if(seen.has(k))err.push('dup:'+seen.get(k));else seen.set(k,q.id);
    if(err.length){bad++;console.log(q.id,err.join(','),q.q.slice(0,80));}
  }
  const ok=c.A===wk.cnt.A&&c.B===wk.cnt.B&&c.C===wk.cnt.C;
  console.log(`${ok?'✓':'✗'} ${wk.n}-апта: ${it.length} (A ${c.A} · B ${c.B} · C ${c.C}) жауап орны A/B/C/D: ${pos.join('/')}`);
}
console.log(bad?`✗ ${bad} қате`:`✓ барлығы ${tot} сұрақ`);
