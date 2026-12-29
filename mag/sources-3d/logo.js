/* Le Mag : mêmes traits ronds que le logo Maliboo, et le « g » est une loupe, Boo */
export const LW=640,LH=330;
/* dessine dans un repère où la ligne de base est à y=216, hauteur d'x 128 */
const R=64,E=28,Yb=216,Yc=Yb-R;
const L=[ // [type, ...]
 ['l',20],['e',116],['m',216],['a',420],['g',560]];
export function traits(){const y0=Yb-206;return{
 l:`M18 ${y0+14}V${Yb-14}`,
 e:`M${111-47} ${Yc+2}H160A50 50 0 1 0 ${111+Math.cos(1.0)*50} ${Yc+Math.sin(1.0)*50}`,
 m:`M204 ${Yb-14}V${Yc}A32 36 0 0 1 268 ${Yc}V${Yb-14}M268 ${Yc}A32 36 0 0 1 332 ${Yc}V${Yb-14}`,
 a:`M473 ${Yc}A50 50 0 1 1 373 ${Yc}A50 50 0 1 1 473 ${Yc}M473 ${Yc-50}V${Yb-14}`,
 g:`M630.5 ${Yc}V${Yb+20}Q630.5 ${Yb+72} 580 ${Yb+72}H552`,gx:572,gy:Yc,gr:60};}
export function svg({texte='#1E0F30',anneau='#76E02F',manche='#3FA512',verre='#fff',trait='#1E0F30',classe=''}={}){const t=traits();return `<svg viewBox="0 0 650 312" class="${classe}" role="img" aria-label="Le Mag"><g fill="none" stroke-linecap="round" stroke-linejoin="round" stroke-width="${E}"><path stroke="${texte}" d="${t.l}"/><path stroke="${texte}" d="${t.e}"/><path stroke="${texte}" d="${t.m}"/><path stroke="${texte}" d="${t.a}"/><path stroke="${anneau}" d="${t.g}"/><path stroke="${manche}" stroke-width="40" d="M566 ${Yb+72}H524"/></g><circle cx="${t.gx}" cy="${t.gy}" r="${t.gr}" fill="${verre}" stroke="${anneau}" stroke-width="25"/><g class="yx" fill="${trait}"><ellipse cx="${t.gx-17}" cy="${t.gy-7}" rx="7" ry="11"/><ellipse cx="${t.gx+17}" cy="${t.gy-7}" rx="7" ry="11"/></g><path d="M${t.gx-17} ${t.gy+14}q17 15 34 0" fill="none" stroke="${trait}" stroke-width="7" stroke-linecap="round"/></svg>`;}
export function dessine(x,X,Y,larg,o={}){const t=traits(),k=larg/650,c={texte:'#1E0F30',anneau:'#76E02F',manche:'#3FA512',verre:'#fff',trait:'#1E0F30',...o};x.save();x.translate(X,Y);x.scale(k,k);x.lineCap=x.lineJoin='round';x.lineWidth=E;x.strokeStyle=c.texte;for(const n of['l','e','m','a'])x.stroke(new Path2D(t[n]));x.strokeStyle=c.anneau;x.stroke(new Path2D(t.g));x.strokeStyle=c.manche;x.lineWidth=40;x.stroke(new Path2D(`M566 ${Yb+72}H524`));x.lineWidth=25;x.beginPath();x.arc(t.gx,t.gy,t.gr,0,7);x.fillStyle=c.verre;x.fill();x.strokeStyle=c.anneau;x.stroke();if(!c.sansvisage){x.fillStyle=c.trait;for(const s of[-1,1]){x.beginPath();x.ellipse(t.gx+17*s,t.gy-7,7,11,0,0,7);x.fill();}x.strokeStyle=c.trait;x.lineWidth=7;x.beginPath();x.moveTo(t.gx-17,t.gy+14);x.quadraticCurveTo(t.gx,t.gy+29,t.gx+17,t.gy+14);x.stroke();}x.restore();}
