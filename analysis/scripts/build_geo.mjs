import {createRequire} from 'module';import fs from 'fs';
const require=createRequire(import.meta.url);
const {geoConicEqualArea,geoNaturalEarth1,geoPath,geoCentroid}=await import('d3-geo');const topo=await import('topojson-client');
const w50=require('world-atlas/countries-50m.json'),w110=require('world-atlas/countries-110m.json');
const S='work';
const subs=JSON.parse(fs.readFileSync(S+'/data.json')).subs;const names=[...new Set(subs.map(s=>s.c))];
const alias={'United States':'United States of America','Czech Republic':'Czechia'};
// label/circle anchors (lon, lat), set by hand so that circles sit inside or beside the country
const at={Belgium:[4.0,50.6],Germany:[10.3,51.1],France:[2.5,46.8],'United States':[-98,39.5],Italy:[12.4,42.9],'United Kingdom':[-1.6,52.7],Netherlands:[5.9,52.9],Poland:[19.3,52.1],Sweden:[15.2,60.2],Spain:[-3.8,40.2],Denmark:[9.4,56.1],Finland:[26,62.8],Hungary:[19.3,47.1],'Czech Republic':[15.4,49.8],Greece:[22.3,39.4],Switzerland:[8.1,46.8],Ireland:[-7.9,53.2],Japan:[138,36.5],Portugal:[-8.1,39.6],Norway:[9.2,61.4],Austria:[14.3,47.5],Luxembourg:[6.5,49.2],India:[79,22],Croatia:[16.2,45.5],Argentina:[-65,-35],Australia:[134,-25],Mexico:[-102,23.5],'United Arab Emirates':[54.2,24],Malta:[14.4,35.9],Estonia:[25.8,58.7],Lithuania:[23.9,55.3]};
for(const n of names)if(!at[n])throw n;
const EU=names.filter(n=>at[n][0]>-12&&at[n][0]<33&&at[n][1]>34);
const r1=s=>s==null?'':s.replace(/-?\d+\.\d+/g,x=>(+x).toFixed(1).replace(/\.0$/,''));
// Europe
const EW=720,EH=700;const bbox={type:'MultiPoint',coordinates:[[-10.5,35.5],[-10.5,60],[30,36],[31,64],[10,66.5],[25,66.5],[0,35]]};
const pe=geoConicEqualArea().parallels([40,62]).rotate([-11,0]).fitExtent([[14,14],[EW-14,EH-14]],bbox).clipExtent([[0,0],[EW,EH]]).precision(.4);
const gs=w50.objects.countries.geometries;const part=n=>gs.filter(g=>g.properties.name===(alias[n]||n));
for(const n of names)if(!part(n).length)console.log('missing',n);
const near=f=>true;
const mergedOther=topo.merge(w50,gs.filter(g=>!EU.some(n=>g.properties.name===(alias[n]||n))));
const path=geoPath(pe);const tidy=d=>{if(!d)return'';return r1(d).split(/(?=M)/).filter(s=>{const c=[...s.matchAll(/(-?[\d.]+),(-?[\d.]+)/g)].map(m=>[+m[1],+m[2]]);const xs=c.map(p=>p[0]),ys=c.map(p=>p[1]);return (Math.max(...xs)-Math.min(...xs))*(Math.max(...ys)-Math.min(...ys))>7}).join('')};
const europe={w:EW,h:EH,other:tidy(path(mergedOther)),c:{}};
for(const n of EU){const [x,y]=pe(at[n]);const f=topo.feature(w50,part(n)[0]);let d=tidy(path(f));if(!d)d=r1(path(f));europe.c[n]={d,x:+x.toFixed(1),y:+y.toFixed(1)}}
// World: plain land, no borders drawn
const WW=720,WH=350;const land=topo.merge(w110,w110.objects.countries.geometries.filter(g=>g.properties.name!=='Antarctica'));
const pw=geoNaturalEarth1().fitExtent([[2,2],[WW-2,WH-2]],{type:'Feature',geometry:land}).precision(.5);
const world={w:WW,h:WH,land:tidy(geoPath(pw)(land)),c:{}};
for(const n of names){const[x,y]=pw(at[n]);world.c[n]={x:+x.toFixed(1),y:+y.toFixed(1)}}
world.eu=EU;const[ex,ey]=pw([8,49.5]);world.eux=+ex.toFixed(1);world.euy=+ey.toFixed(1);
const out=JSON.stringify({europe,world});fs.writeFileSync(S+'/geo.json',out);console.log(out.length,EU.length,europe.other.length,world.land.length,Object.entries(europe.c).map(([n,c])=>n+':'+c.d.length+'@'+c.x+','+c.y).join(' '));
