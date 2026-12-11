/* ---------- diff ---------- */
/* Code that only moves between lines has the same tokens. Comments count as tokens, so changed comments are never hidden. */
const TOK=/\/\*[\s\S]*?\*\/|\/\/[^\n]*|"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|[A-Za-z_]\w*|\d[\w.]*|<<=|>>=|\.\.\.|->|\+\+|--|<<|>>|<=|>=|==|!=|&&|\|\||[-+*\/%&|^]=|\S/g;
const sameTokens=(x,y)=>{const p=x.match(TOK),q=y.match(TOK);return !!p&&!!q&&p.length===q.length&&p.every((t,i)=>t===q[i])};
const cLike=p=>/\.(c|h|cc|cpp|cxx|hpp|hh|java|cs|js|ts|go|rs|kt|swift)$/i.test(p);
function diff(a,b,ign,same){
 const norm=ign?(x=>x.replace(/\s+/g,'')):(x=>x);
 const ka=a.map(norm),kb=b.map(norm);
 let p=0;while(p<a.length&&p<b.length&&ka[p]===kb[p])p++;
 let ea=a.length,eb=b.length;while(ea>p&&eb>p&&ka[ea-1]===kb[eb-1]){ea--;eb--}
 const A=ka.slice(p,ea),B=kb.slice(p,eb),n=A.length,m=B.length,mid=[];
 if(n*m>25e6){for(let i=0;i<n;i++)mid.push(['-',p+i]);for(let j=0;j<m;j++)mid.push(['+',p+j])}
 else{
  const w=m+1,L=new Uint32Array((n+1)*w);
  for(let i=n-1;i>=0;i--)for(let j=m-1;j>=0;j--)L[i*w+j]=A[i]===B[j]?L[(i+1)*w+j+1]+1:Math.max(L[(i+1)*w+j],L[i*w+j+1]);
  let i=0,j=0;
  while(i<n&&j<m){if(A[i]===B[j]){mid.push([' ',p+j]);i++;j++}else if(L[(i+1)*w+j]>=L[i*w+j+1]){mid.push(['-',p+i]);i++}else{mid.push(['+',p+j]);j++}}
  while(i<n){mid.push(['-',p+i]);i++}while(j<m){mid.push(['+',p+j]);j++}
 }
 const ops=[];let ai=1,bi=1;
 const push=(t,s,x)=>{ops.push({t,s,x,src:t==='-'?'a':'b',a:t==='+'?null:ai,b:t==='-'?null:bi});if(t!=='+')ai++;if(t!=='-')bi++};
 for(let k=0;k<p;k++)push(' ',b[k],k);
 for(const[t,x]of mid)push(t,t==='-'?a[x]:b[x],x);
 for(let k=0;k<a.length-ea;k++)push(' ',b[eb+k],eb+k);
  if(same)for(let i=0;i<ops.length;){
  if(ops[i].t===' '){i++;continue}
  let j=i;while(j<ops.length&&ops[j].t!==' ')j++;
  const run=ops.slice(i,j),d=run.filter(o=>o.t==='-'),n=run.filter(o=>o.t==='+');
  if(d.length&&n.length&&same(d.map(o=>o.s).join('\n'),n.map(o=>o.s).join('\n')))run.forEach(o=>{o.rf=true});
  i=j;
 }
 return ops;
}
function pairs(ops){
 const rows=[];let i=0;
 while(i<ops.length){
  if(ops[i].t===' '){rows.push({l:ops[i],r:ops[i]});i++;continue}
  const d=[],a=[];while(i<ops.length&&ops[i].t!==' '){(ops[i].t==='-'?d:a).push(ops[i]);i++}
  for(let k=0;k<Math.max(d.length,a.length);k++)rows.push({l:d[k]||null,r:a[k]||null});
 }
 return rows;
}

