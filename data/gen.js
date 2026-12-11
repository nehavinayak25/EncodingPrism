const {rng}=require('./maths.js');
const r=rng(2027),R=(a,b)=>a+(b-a)*r(),f1=v=>Math.round(v*10)/10;
// Metro crowd: crowded in the morning (5-9) and evening (17-21) rush, temperature is irrelevant
const day={X:[],y:[],f:["Hour of day (0-24)","Temperature (°C)"],c:["Normal","Crowded"]};
for(let i=0;i<48;i++){const h=f1(i===0?0:i===1?24:R(0,24));day.X.push([h,f1(R(18,34))]);day.y.push((h>=5&&h<9)||(h>=17&&h<21)?1:0)}
// Order size: same mix of rice and lentils, small orders vs bulk orders
const ord={X:[],y:[],f:["Rice (kg)","Lentils (kg)"],c:["Small order","Bulk order"]};
for(let i=0;i<36;i++){const big=i%2,rr=big?R(5,9):R(1,3),p=R(0.3,1.25);ord.X.push([f1(rr*Math.cos(p)),f1(rr*Math.sin(p))]);ord.y.push(big)}
console.log(JSON.stringify({metro:day,order:ord}));
