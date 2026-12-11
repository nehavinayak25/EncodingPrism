const m=require('./m2.js'),D=m.DATA,P=Math.PI,o=(e,x={})=>Object.assign({enc:e,bits:2,range:P,t:1,inter:false,std:false},x);
const fs=require('fs');const mm=require('./maths.js');
const r={};const acc=(d,op)=>+(m.looAcc(D[d].X,D[d].y,op).acc*100).toFixed(1);
r.chai_t={};for(const t of [0.5,1,1.5,2,2.5,3,4,5,6])r.chai_t[t]={acc:acc('chai',o('time',{t})),sd:+mm.offDiag(mm.kernel(D.chai.X,o('time',{t}))).sd.toFixed(3)};
r.chai_bits={};for(const b of [1,2,3])r.chai_bits[b]=acc('chai',o('basis',{bits:b}));
r.order={amp:acc('order',o('amplitude')),ampstd:acc('order',o('amplitude',{std:true})),angle:acc('order',o('angle')),basis:acc('order',o('basis'))};
r.metro={};for(const [k,c,L] of [['pi_L1',P,1],['2pi_L1',2*P,1],['4pi_L1',4*P,1],['2pi_L2',2*P,2],['pi_L4',P,4],['6pi_L1',6*P,1]]){const f=mm.fourierFit(D.metro.X,D.metro.y,c,L,0.3);r.metro[k]={train:+(f.train*100).toFixed(1),loo:+(f.loo*100).toFixed(1),nfeat:f.nfeat}}
r.noise={};for(const k of [0,2,4,8,12]){const X=mm.addNoise(D.chai.X,k),K=mm.kernel(X,o('angle')),s=mm.offDiag(K);const z=S=>+(mm.offDiag(mm.shotKernel(K,S,31)).v.filter(v=>v===0).length/s.v.length*100).toFixed(1);r.noise[k]={q:2+k,mean:+s.mean.toFixed(4),sd:+s.sd.toFixed(4),zero100:z(100),zero1000:z(1000),zero10000:z(10000)}}
r.sizes=Object.fromEntries(Object.entries(D).map(([k,v])=>[k,{n:v.X.length,f:v.f.length,pos:v.y.filter(x=>x).length}]));
fs.writeFileSync('results.json',JSON.stringify(r,null,1));console.log(JSON.stringify(r));
