const A=require('node:assert/strict'),D=require('../data'),E=require('../engine'),O=require('./v8-logic-signature.json');
const signature=x=>({id:x.id,cat:x.cat,type:x.type,icon:x.icon,mark:x.mark,paths:x.paths,attrs:x.attrs,condition:x.condition,stateOf:x.stateOf,family:x.family,advisory:x.advisory,sourceIds:x.sourceIds});
A.deepEqual(JSON.parse(JSON.stringify(D.items.map(signature))),O.items);A.deepEqual(D.states,O.states);A.deepEqual(E.predicates.map(({label,...x})=>x),O.predicates);
for(const x of D.items){const y=D.decision(x);for(const str of [x.name,y.why,...(y.action?[y.action]:[])]){A(str.en.trim());A(str.ar.trim());A(!/(?:^|\s)(?:وين|هاي|هون|شوف)(?:\s|$)|بتحدد|الغلطة|زبالة|زباله|رح تظهر|حطه/.test(str.ar),str.ar);}}
console.log('PASS: all 79 names, explanations and available actions in both languages; item metadata, routes, attributes, state groups and predicate semantics identical to V8.');
