import {test} from 'node:test';import assert from 'node:assert/strict';import {draw,initial,validate} from './store.js';
test('initial dataset valid',()=>assert.ok(validate(initial())));
test('random draw has no repeated cards before exhausting pool',()=>{let p=Array.from({length:40},(_,i)=>({id:String(i)}));let a=draw(p,[],20);let b=draw(p,a.seen,20);assert.equal(new Set([...a.ids,...b.ids]).size,40);let c=draw(p,b.seen,20);assert.equal(new Set(c.ids).size,20)});
test('small pools produce unique cards',()=>{const a=draw([{id:'a'},{id:'b'}],[],2);assert.equal(new Set(a.ids).size,2)});
