import {dessine} from './logo.js';import {choisir,COUL} from './objets.js';
/* un titre de magazine : une grosse accroche, une petite ligne */
export function accroche(t){const nb='\u00a0';let m=t.match(/^(.+?\?)\s+(.+)$/);if(m)return[m[1],m[2]];m=t.match(/^(.+?)\u00a0:\s+(.+)$/);if(m){if(m[1].length<13)return[m[2][0].toUpperCase()+m[2].slice(1),m[1]];return[m[1],m[2][0].toUpperCase()+m[2].slice(1)];}return[t,''];}
export function habille(a){a.o=choisir(a);a.k=COUL[a.o];[a.g,a.p]=accroche(a.t);return a;}
export function lignes(x,t,l){const m=t.split(' '),r=[];let c='';for(const w of m){const e=c?c+' '+w:w;if(x.measureText(e).width>l&&c){r.push(c);c=w;}else c=e;}if(c)r.push(c);return r;}
const F='"Bricolage",sans-serif',TX='"Figtree",sans-serif';
export function titre(x,t,l,hmax,max,min){let s=max,L;for(;s>min;s-=2){x.font=`800 ${s}px ${F}`;L=lignes(x,t,l);if(L.length*s*.94<=hmax&&L.every(q=>x.measureText(q).width<=l))break;}x.font=`800 ${s}px ${F}`;for(let q=l;q>l*.5;q-=6){const M=lignes(x,t,q);if(M.length>L.length||M.some(z=>x.measureText(z).width>q))break;L=M;}return[s,L];}
export function barres(x,X,Y,l,h,c,n){x.fillStyle='#fff';x.fillRect(X,Y,l,h);x.fillStyle='#14091f';let q=n*7919+13,p=X+l*.07;while(p<X+l*.93){q=(q*1103515245+12345)&0x7fffffff;const w=1+(q>>8)%4,g=1+(q>>14)%3,u=l/90;if(p+w*u<X+l*.93)x.fillRect(p,Y+h*.08,w*u,h*.68);p+=(w+g)*u;}x.font=`600 ${h*.15}px ${TX}`;x.textAlign='center';x.textBaseline='alphabetic';x.fillText(c,X+l/2,Y+h*.94);x.textAlign='left';}
/* couverture portrait, pour le kiosque et le sommaire */
export function imprime(a,W,H,photo){const c=document.createElement('canvas');c.width=W;c.height=H;const x=c.getContext('2d'),[f,e,,]=a.k,u=W/600;x.fillStyle=f;x.fillRect(0,0,W,H);const g=x.createRadialGradient(W*.5,H*.5,0,W*.5,H*.5,W*.8);g.addColorStop(0,'rgba(255,255,255,.26)');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(0,0,W,H);
 const cl=e.toLowerCase()==='#1e0f30'||e==='#14265C';dessine(x,28*u,26*u,W-56*u,{texte:e,anneau:logoVert(f)?e:'#76E02F',manche:logoVert(f)?e:'#3FA512'});
 x.fillStyle=e;x.font=`600 ${20*u}px ${TX}`;x.textBaseline='alphabetic';x.fillText(`n° ${a.n}`,30*u,262*u);
 const s=W*.92;x.save();x.globalAlpha=.26;x.fillStyle='#000';x.filter=`blur(${22*u}px)`;x.beginPath();x.ellipse(W*.52,H*.655,W*.25,W*.05,0,0,7);x.fill();x.restore();x.drawImage(photo,W*.52-s/2,H*.455-s/2,s,s);
 const[z,L]=titre(x,a.g,W-60*u,150*u,62*u,26*u);x.fillStyle=e;x.font=`800 ${z}px ${F}`;let y=H-34*u-(L.length-1)*z*.94;L.forEach((q,i)=>x.fillText(q,30*u,y+i*z*.94));return c;}
export const logoVert=f=>['#76E02F','#CDEFE3','#FFD23F'].includes(f);
