/* Deterministic, three-valued predicate audit. No user-belief inference. */
const RuleEngine=(()=>{
 const known=x=>['green','black','special'].includes(x.paths.tad);
 const route=x=>x.paths.tad;
 const predicates=[
 {id:'plastic',field:'material',value:'plastic',label:['Made of plastic','مصنوع من البلاستيك']},
 {id:'paper',field:'material',value:'paper',label:['Made of paper/cardboard','مصنوع من الورق أو الكرتون']},
 {id:'metal',field:'material',value:'metal',label:['Made of metal','مصنوع من المعدن']},
 {id:'glass',field:'material',value:'glass',label:['Made of glass','مصنوع من الزجاج']},
 {id:'pack',field:'packaging',value:true,label:['A package or container','عبوة أو غلاف']},
 {id:'dry',field:'dry',value:true,label:['Dry','جاف']},
 {id:'mark',field:'mark',value:true,label:['Has a visible plastic resin code','عليه رمز نوع البلاستيك ظاهر']},
 {id:'pet',field:'preparedPet',value:true,label:['A dry PET drink bottle','زجاجة مشروب PET جافة']},
 {id:'bag',field:'type',value:'bag',label:['A plastic shopping bag','كيس تسوق بلاستيكي']},
 {id:'textile',field:'type',value:'textile',label:['A textile item','قطعة نسيج']},
 {id:'electronic',field:'type',value:'electronic',label:['An electronic device','جهاز إلكتروني']},
 {id:'food',field:'material',value:'food',label:['Food waste','مخلفات طعام']}
 ];
 const get=id=>predicates.find(p=>p.id===id);
 function match(x,ids){let unknown=false;for(const id of ids){const p=get(id);if(!p)throw Error('Unknown predicate');const a=x.attrs[p.field];if(a==null)unknown=true;else if(a!==p.value)return false;}return unknown?null:true;}
 function audit(catalog,ids,target){if(!ids.length||!['green','black','special'].includes(target))throw Error('Invalid rule');const out={supports:[],exceptions:[],unresolved:[],unclassified:[],outside:[]};for(const x of catalog){const m=match(x,ids);out[m===false?'outside':m===null?'unclassified':!known(x)?'unresolved':route(x)===target?'supports':'exceptions'].push(x);}return out;}
 // Candidate contrasts are generated from actual feature matches and opposite documented routes.
 // Priorities are design choices, not measured error risk. Prefer similar products, then selected examples.
 const similarity=(a,b)=>['material','packaging','dry','mark','type'].reduce((s,k)=>s+(a.attrs[k]!=null&&a.attrs[k]===b.attrs[k]?({material:5,packaging:2,dry:1,mark:2,type:4}[k]):0),0);
 function contrasts(selected,catalog){const ids=new Set(selected.map(x=>x.id)), pairs=[];for(const a of selected.filter(known))for(const b of catalog.filter(known)){if(a.id===b.id||route(a)===route(b))continue;for(const p of predicates.filter(p=>['plastic','mark','paper','metal','glass'].includes(p.id))){if(match(a,[p.id])!==true||match(b,[p.id])!==true)continue;if(p.id==='mark'&&a.attrs.material!==b.attrs.material)continue;const score=similarity(a,b)+({plastic:8,mark:7,pack:3,dry:1}[p.id]||3)+Number(ids.has(b.id))*2;pairs.push({a,b,p,score});}}return pairs.sort((a,b)=>b.score-a.score||a.a.id.localeCompare(b.a.id)||a.b.id.localeCompare(b.b.id)||a.p.id.localeCompare(b.p.id));}
 function plan(selected,catalog){const groups={green:[],black:[],special:[],confirm:[],unknown:[]};for(const x of selected)(groups[route(x)]||groups.unknown).push(x);return {groups,contrast:contrasts(selected,catalog)[0]||null};}
 function narrow(catalog,ids,target){const base=audit(catalog,ids,target);if(!base.exceptions.length)return [];return predicates.filter(p=>!ids.includes(p.id)).map(p=>({p,result:audit(catalog,[...ids,p.id],target)})).filter(x=>x.result.supports.length&&x.result.exceptions.length===0&&x.result.unresolved.length===0).sort((a,b)=>familyCount(b.result.supports)-familyCount(a.result.supports)||a.result.unclassified.length-b.result.unclassified.length||a.p.id.localeCompare(b.p.id));}
 const familyCount=items=>new Set(items.map(x=>x.family||x.id)).size;
 return {familyCount,known,route,predicates,get,match,audit,contrasts,plan,narrow};})();
if(typeof module!=='undefined')module.exports=RuleEngine;
