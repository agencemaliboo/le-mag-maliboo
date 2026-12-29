import * as T from 'three';import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js';import {photos,O,COUL} from './objets.js';
const R=new T.WebGLRenderer({antialias:true,alpha:true});R.toneMapping=T.NeutralToneMapping;const pm=new T.PMREMGenerator(R),env=pm.fromScene(new RoomEnvironment(),.03).texture;
const P=photos(R,env,Object.keys(O),900);window.__i={};for(const k in P)window.__i[k]=P[k].toDataURL('image/webp',.9);window.__c=COUL;document.title='ok';
