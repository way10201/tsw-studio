import {documentCards} from './flashcard-seeds-v07.js';
// Canonical groups share cards across compatible Speaking / Writing tasks.
export const groups=[
  {id:'photo',label:'사진 묘사',parts:['s2','w1'],detail:'S Part 2 · W Part 1'},
  {id:'opinion',label:'답변 · 의견 표현',parts:['s3','s5','w3'],detail:'S Part 3 · S Part 5 · W Part 3'},
  {id:'schedule',label:'일정표 · 정보 활용',parts:['s4'],detail:'S Part 4'},
  {id:'email',label:'이메일',parts:['w2'],detail:'W Part 2'}
];
export const types=[['vocab','단어·어휘'],['sentence','만능문장']];
export const groupOf=part=>groups.find(g=>g.parts.includes(part))?.id||'other';
export const groupLabel=part=>groups.find(g=>g.parts.includes(part))?.detail||part;
export const typeLabel=deck=>types.find(([id])=>id===deck)?.[1]||deck;
export const norm=en=>en.trim().toLowerCase().replace(/[‘’]/g,"'").replace(/\s+/g,' ').replace(/[.!?]+$/,'');
const key=c=>`${groupOf(c.part)}|${c.deck==='word'?'vocab':c.deck}|${norm(c.en)}`;
export function migrateCards(state){
  if(state.flashcardSchema===3)return state;
  // Preserve all personal cards and their IDs except retired reading cards; retain those in a backup-only archive.
  const cards=state.cards.filter(c=>c.part!=='s1').map(c=>c.deck==='word'?{...c,deck:'vocab'}:c);
  const keys=new Set(cards.map(key)),ids=new Set(cards.map(c=>c.id));
  for(const c of documentCards){if(!keys.has(key(c))&&!ids.has(c.id)){cards.push({...c});keys.add(key(c));ids.add(c.id)}}
  const archivedReadingCards=[...(state.archivedReadingCards||[]),...state.cards.filter(c=>c.part==='s1')];
  return {...state,flashcardSchema:3,cards,archivedReadingCards};
}
export function filterCards(cards,group='all',type='all',ratings={},status='all'){
  return cards.filter(c=>c.part!=='s1'&&(group==='all'||(Array.isArray(group)?group.includes(groupOf(c.part)):groupOf(c.part)===group))&&(type==='all'||(c.deck==='word'?'vocab':c.deck)===type)&&(!(status===true||status==='missed')||ratings[c.id]==='missed')&&(status!=='new'||!ratings[c.id]));
}
export const duplicateCard=(cards,c)=>cards.some(x=>x.id!==c.id&&key(x)===key(c));
export function speakCard(text,rate=1,api=globalThis){
  if(!api.speechSynthesis||!api.SpeechSynthesisUtterance||!text)return false;
  try{
    const synth=api.speechSynthesis,u=new api.SpeechSynthesisUtterance(text);
    u.lang='en-US';u.rate=rate;
    const voices=synth.getVoices?.()||[];
    const voice=voices.find(v=>v.lang.toLowerCase()==='en-us')||voices.find(v=>v.lang.toLowerCase().startsWith('en'));
    if(voice)u.voice=voice;
    synth.cancel();synth.speak(u);return true;
  }catch{return false}
}
