import {migrateCards} from './flashcards.js';
import {seedCards,readings} from './data.js';
const KEY='tsw-studio-v1';
export const initial=()=>migrateCards({cards:structuredClone(seedCards),ratings:{},seen:[],readings:structuredClone(readings)});
export function load(){try{const x=JSON.parse(localStorage.getItem(KEY));return validate(x)?migrateCards(x):initial()}catch{return initial()}}
export function save(state){localStorage.setItem(KEY,JSON.stringify(state))}
export function validate(x){return !!x&&Array.isArray(x.cards)&&x.cards.every(c=>typeof c.id==='string'&&typeof c.ko==='string'&&typeof c.en==='string'&&typeof c.part==='string'&&['word','vocab','sentence'].includes(c.deck))&&new Set(x.cards.map(c=>c.id)).size===x.cards.length&&x.ratings&&typeof x.ratings==='object'&&Array.isArray(x.seen)&&Array.isArray(x.readings)&&x.readings.every(r=>typeof r.id==='string'&&typeof r.title==='string'&&typeof r.text==='string')}
export function shuffle(a,random=Math.random){a=[...a];for(let i=a.length-1;i>0;i--){let j=Math.floor(random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a}
export function draw(pool,seen,count,random=Math.random){const ids=pool.map(c=>c.id);const eligible=new Set(ids);const unseen=shuffle(ids.filter(id=>!seen.includes(id)),random);let next=unseen.slice(0,count),history=[...seen];if(next.length<count){history=history.filter(id=>!eligible.has(id));next=next.concat(shuffle(ids.filter(id=>!next.includes(id)),random).slice(0,count-next.length))}return {ids:next,seen:[...new Set(history.concat(next))]}}
