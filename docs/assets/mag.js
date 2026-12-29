(function(){var d=document,q=function(s){return[].slice.call(d.querySelectorAll(s));};
// filtres de la page « Tous les articles »
q('[data-filtre]').forEach(function(b){b.addEventListener('click',function(){q('[data-filtre]').forEach(function(x){x.setAttribute('aria-pressed',x===b);});var f=b.getAttribute('data-filtre'),n=0;q('.grille .cou').forEach(function(c){c.hidden=f!=='tous'&&c.getAttribute('data-rub')!==f;if(!c.hidden)n++;});var v=d.querySelector('.vide');if(v)v.hidden=n>0;});});
// prochain numéro : lundi ou jeudi
var j=['dimanche','lundi','mardi','mercredi','jeudi','vendredi','samedi'],m=['janvier','février','mars','avril','mai','juin','juillet','août','septembre','octobre','novembre','décembre'],t=new Date();do{t.setDate(t.getDate()+1);}while(t.getDay()!==1&&t.getDay()!==4);q('[data-prochain]').forEach(function(e){e.textContent=j[t.getDay()]+' '+(t.getDate()===1?'1er':t.getDate())+' '+m[t.getMonth()];});})();
