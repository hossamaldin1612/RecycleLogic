/* Deterministic, three-valued predicate audit. No user-belief inference. */
const RuleEngine=(()=>{
 const known=x=>!x.advisory&&['green','black','special'].includes(x.paths.tad);
 const route=x=>x.paths.tad;
 const predicates=[
 {id:'plastic',field:'material',value:'plastic',label:['Made of plastic','مصنوع من البلاستيك']},
 {id:'paper',field:'material',value:'paper',label:['Made of paper/cardboard','مصنوع من الورق أو الكرتون']},
 {id:'metal',field:'material',value:'metal',label:['Made of metal','مصنوع من المعدن']},
 {id:'glass',field:'material',value:'glass',label:['Made of glass','مصنوع من الزجاج']},
 {id:'pack',field:'packaging',value:true,label:['A package or container','عبوة أو غلاف']},
 {id:'dry',field:'dry',value:true,label:['Dry','جاف']},
 {id:'mark',field:'mark',value:true,label:['Has a visible plastic identification code','يحمل رمزاً ظاهراً لنوع البلاستيك']},
 {id:'pet',field:'preparedPet',value:true,label:['A dry PET drink bottle','زجاجة مشروب PET جافة']},
 {id:'bag',field:'type',value:'bag',label:['A plastic shopping bag','كيس تسوق بلاستيكي']},
 {id:'textile',field:'type',value:'textile',label:['A textile item','قطعة من المنسوجات']},
 {id:'electronic',field:'type',value:'electronic',label:['An electronic device','جهاز إلكتروني']},
 {id:'food',field:'material',value:'food',label:['Food waste','من مخلفات الطعام']}
 ];
 const get=id=>predicates.find(p=>p.id===id);
 function match(x,ids){let unknown=false;for(const id of ids){const p=get(id);if(!p)throw Error('Unknown predicate');const a=x.attrs[p.field];if(a==null)unknown=true;else if(a!==p.value)return false;}return unknown?null:true;}
 function audit(catalog,ids,target){if(!ids.length||!['green','black','special'].includes(target))throw Error('Invalid rule');const out={supports:[],exceptions:[],unresolved:[],unclassified:[],outside:[]};for(const x of catalog){const m=match(x,ids);out[m===false?'outside':m===null?'unclassified':!known(x)?'unresolved':route(x)===target?'supports':'exceptions'].push(x);}return out;}
 // Candidate contrasts are generated from actual feature matches and opposite documented routes.
 // Priorities are design choices, not measured error risk. Prefer similar products, then selected examples.
 const similarity=(a,b)=>['material','packaging','dry','mark','type'].reduce((s,k)=>s+(a.attrs[k]!=null&&a.attrs[k]===b.attrs[k]?({material:5,packaging:2,dry:1,mark:2,type:4}[k]):0),0);
 function contrasts(selected,catalog){const ids=new Set(selected.map(x=>x.id)), pairs=[];for(const a of selected.filter(known))for(const b of catalog.filter(known)){if(a.id===b.id||route(a)===route(b))continue;for(const p of predicates.filter(p=>['plastic','mark','paper','metal','glass'].includes(p.id))){if(match(a,[p.id])!==true||match(b,[p.id])!==true)continue;if(p.id==='mark'&&a.attrs.material!==b.attrs.material)continue;const score=similarity(a,b)+({plastic:8,mark:7,pack:3,dry:1}[p.id]||3)+Number(ids.has(b.id))*2;pairs.push({a,b,p,score});}}return pairs.sort((a,b)=>b.score-a.score||a.a.id.localeCompare(b.a.id)||a.b.id.localeCompare(b.b.id)||a.p.id.localeCompare(b.p.id));}
 // Explanations are deliberately separate from documented route contrasts.
 const pairKey=(a,b)=>[a,b].sort().join('|');
 const relations=new Map();
 function relation(a,b,kind,label){relations.set(pairKey(a,b),{kind,label});}
 relation('box','pizza','condition',['Plain dry cardboard vs greasy cardboard. The greasy case is not established by this reference.','الكرتون العادي الجاف مشمول بالإرشادات، أما الكرتون الملوث بالدهون فلا تحدد الإرشادات وجهته.']);
 for(const b of ['bag','bagcode'])relation('paperbag',b,'shape',['Both are bags, but paper and single-use plastic have different routes in the 2023 guide.','كلاهما كيس، لكن الورق والبلاستيك أحادي الاستخدام لهما مساران مختلفان في دليل 2023.']);
 for(const a of ['water','juice','soda','tea'])for(const b of ['shampoo','detergent','carton','cap'])relation(a,b,'boundary',['The dry PET drink-bottle category is documented; the other product is not confirmed by this guide.','فئة زجاجات المشروبات PET الجافة موثقة؛ أما المنتج الآخر فلم يحسمه هذا الدليل.']);
 for(const a of ['can','metal2'])for(const b of ['tuna','foil','spoon'])relation(a,b,'boundary',['The guide lists dry aluminium cans, not every metal product. The other item needs confirmation.','الدليل يذكر علب الألمنيوم الجافة، وليس كل منتجات المعدن. تحتاج القطعة الأخرى إلى تحقق.']);
 for(const a of ['paper','drawing','newspaper','envelope','paperbag'])for(const b of ['receipt','tissue','coffeecup'])relation(a,b,'boundary',['Plain dry paper is documented. This other paper product or composite is not confirmed.','الورق العادي الجاف موثق، أما المنتج الورقي الآخر أو متعدد المواد فغير محسوم.']);
 for(const a of ['cereal','box','shoebox','tube'])for(const b of ['carton','coffeecup'])relation(a,b,'boundary',['Plain dry cardboard is documented; composite packaging is not confirmed by the same guide.','الكرتون العادي الجاف موثق؛ أما العبوة متعددة المواد فغير محسومة في الدليل نفسه.']);
 for(const a of ['jar','bottleGlass'])for(const b of ['mirror','drinkingglass','ceramic'])relation(a,b,'boundary',['Intact dry glass containers are documented; the other product needs separate confirmation.','العبوات الزجاجية السليمة والجافة موثقة؛ أما المنتج الآخر فيحتاج تحققاً منفصلاً.']);
 function explanations(selected,catalog){
  const ids=new Set(selected.map(x=>x.id)), pairs=new Map();
  const priority={route:4,shape:4,condition:3,boundary:2,principle:1};
  const put=(a,b,kind,label,p=null,score=0)=>{const k=pairKey(a.id,b.id),entry={a,b,kind,label,p,score,both:ids.has(b.id)&&ids.has(a.id)};const old=pairs.get(k);if(!old||priority[kind]>priority[old.kind]||(priority[kind]===priority[old.kind]&&score>old.score))pairs.set(k,entry);};
  for(const a of selected)for(const b of catalog){if(a.id===b.id)continue;
   const opposite=known(a)&&known(b)&&route(a)!==route(b), boundary=(known(a)&&route(b)==='unknown')||(known(b)&&route(a)==='unknown');
   const sameObject=a.stateOf===b.id||b.stateOf===a.id;
   if(sameObject&&boundary)put(a,b,'condition',['Same object, different condition. The altered condition is not confirmed by this guide; it is not a confirmed rejection.','القطعة نفسها في حالتين مختلفتين. عدم تحديد وجهة الحالة الأخرى لا يعني رفضها.'],null,40);
   const rel=relations.get(pairKey(a.id,b.id));if(rel&&(rel.kind==='shape'?opposite:boundary))put(a,b,rel.kind,rel.label,rel.kind==='shape'?get('pack'):null,30);
   if(known(a)&&known(b)&&route(a)===route(b)&&a.family!==b.family&&route(a)==='green'&&a.attrs.dry===true&&b.attrs.dry===true&&ids.has(b.id))put(a,b,'principle',['Different products in documented dry recyclable categories. Being dry alone is not sufficient for acceptance.','منتجان مختلفان ضمن فئات المواد الجافة الموثقة. الجفاف وحده لا يكفي للقبول.'],get('dry'),0);
  }
  for(const c of contrasts(selected,catalog))put(c.a,c.b,'route',null,c.p,c.score);
  const rank=c=>priority[c.kind]-((c.kind==='route'||c.kind==='shape')&&[c.a,c.b].some(x=>['bag','straw'].includes(x.type))?2:0);
  return [...pairs.values()].sort((a,b)=>Number(b.both)-Number(a.both)||rank(b)-rank(a)||b.score-a.score||pairKey(a.a.id,a.b.id).localeCompare(pairKey(b.a.id,b.b.id)));
 }
 function concept(c){if(c.kind==='condition')return 'condition:'+ (c.a.attrs.material||c.a.family);if(c.kind==='principle')return 'dry-category';if(c.kind==='advisory')return c.lesson;if(c.kind==='route')return 'route:'+c.p.id+':'+[route(c.a),route(c.b)].sort().join(':');return c.kind+':'+[c.a.family,c.b.family].sort().join(':');}
 function basket(selected,catalog){const ids=new Set(selected.map(x=>x.id)),all=explanations(selected,catalog);const links=[['hot-charcoal','cold-ash','heat',['Cooling addresses the heat hazard, but does not establish a bin.','التبريد يعالج خطر الحرارة لكنه لا يحدد الحاوية.']],['chair','tyre','bulky-exclusion',['Both are large; furniture is listed for pickup, tyres are explicitly excluded.','كلاهما من المخلفات كبيرة الحجم، لكن خدمة الجمع المنزلية تشمل الأثاث وتستثني الإطارات.']],['mattress','tyre','bulky-exclusion',['Mattresses are listed for household collection; tyres are excluded.','المراتب مدرجة للجمع المنزلي والإطارات مستثناة.']],['can','gas-canister','pressure',['Both are metal, but pressure and fire hazards override material similarity.','كلاهما معدني، لكن مخاطر الضغط والاشتعال تستدعي طريقة تعامل مختلفة.']],['can','paint-can','residue-hazard',['A drink can and a paint container have different safety and collection requirements.','علبة المشروب وعبوة الدهان تختلفان في متطلبات السلامة والجمع.']],['palm-frond','banana','garden-food',['Garden trimmings and food scraps are not the same collection stream.','تختلف خدمة جمع مخلفات الحدائق عن مسار التخلص من بقايا الطعام.']]];
 for(const [i,j,lesson,label] of links){if(!ids.has(i)&&!ids.has(j))continue;const a=catalog.find(x=>x.id===i),b=catalog.find(x=>x.id===j);if(a&&b)all.push({a,b,kind:'advisory',lesson,label,p:null,score:45,both:ids.has(i)&&ids.has(j)});}
 all.sort((a,b)=>Number(b.both)-Number(a.both)||Number(b.kind==='advisory')-Number(a.kind==='advisory')||Number(b.kind==='condition')-Number(a.kind==='condition')||b.score-a.score||pairKey(a.a.id,a.b.id).localeCompare(pairKey(b.a.id,b.b.id)));const seen=new Set();return all.filter(c=>{const k=concept(c);if(seen.has(k))return false;seen.add(k);return true;});}
 function plan(selected,catalog){const groups={safety:[],green:[],black:[],special:[],bulky:[],confirm:[],unknown:[]};for(const x of selected)(groups[route(x)]||groups.unknown).push(x);const comparisons=basket(selected,catalog);return {groups,contrast:comparisons[0]||null,comparisons};}
 function narrow(catalog,ids,target){const base=audit(catalog,ids,target);if(!base.exceptions.length)return [];return predicates.filter(p=>!ids.includes(p.id)&&!ids.some(id=>get(id).field===p.field)).map(p=>{const result=audit(catalog,[...ids,p.id],target),retained=result.supports,keep=new Set(retained.map(x=>x.id)),excluded=base.supports.filter(x=>!keep.has(x.id));return {p,result,retained,excluded,removedExceptions:base.exceptions.filter(x=>!result.exceptions.some(y=>y.id===x.id))};}).filter(x=>x.result.supports.length&&x.result.exceptions.length===0&&x.result.unresolved.length===0).sort((a,b)=>familyCount(b.retained)-familyCount(a.retained)||b.retained.length-a.retained.length||a.result.unclassified.length-b.result.unclassified.length||a.p.id.localeCompare(b.p.id));}
 const familyCount=items=>new Set(items.map(x=>x.family||x.id)).size;
 return {familyCount,known,route,predicates,get,match,audit,contrasts,explanations,plan,narrow};})();
if(typeof module!=='undefined')module.exports=RuleEngine;

const RuleRepair=(()=>{
const and=(a,b)=>a===false||b===false?false:a==null||b==null?null:true;
// Existing catalog family metadata expresses product identities, not route labels.
// Categories deliberately follow the May 2023 published examples; no expansion to all plastic/metal/glass.
const categories={pet:['pet'],paper:['plain-paper','cardboard','paperbag'],aluminium:['aluminium-can'],glass:['glass-container']};
const categoryMatch=(x,cat)=>{if(!x.family)return null;return categories[cat].includes(x.family);};
function evidenceCondition(x,cats){return and(x.attrs.dry??null,cats.some(c=>categoryMatch(x,c)===true)?true:cats.some(c=>categoryMatch(x,c)===null)?null:false);}
function partition(items,match,target){const o={supports:[],exceptions:[],unresolved:[],unclassified:[],outside:[]};for(const x of items){const m=match(x);o[m===false?'outside':m===null?'unclassified':!RuleEngine.known(x)?'unresolved':RuleEngine.route(x)===target?'supports':'exceptions'].push(x);}return o;}
function evaluate(items,ids,target,extra,label){const base=RuleEngine.audit(items,ids,target),matches=x=>and(RuleEngine.match(x,ids),extra(x)),result=partition(items,matches,target);return {label,result,retained:base.supports.filter(x=>matches(x)===true),excluded:base.supports.filter(x=>matches(x)===false),uncertainPositive:base.supports.filter(x=>matches(x)===null),resolvedExceptions:base.exceptions.filter(x=>matches(x)===false),uncertainExceptions:base.exceptions.filter(x=>matches(x)===null),remainingExceptions:base.exceptions.filter(x=>matches(x)===true)};}
function candidates(items,ids,target){const base=RuleEngine.audit(items,ids,target);if(!base.exceptions.length)return [];const out=[];for(const p of RuleEngine.predicates.filter(p=>!ids.includes(p.id)&&!ids.some(id=>RuleEngine.get(id).field===p.field)))out.push(evaluate(items,ids,target,x=>RuleEngine.match(x,[p.id]),p.id));if(target==='green'){const keys=Object.keys(categories);for(let bits=1;bits<1<<keys.length;bits++){const c=keys.filter((_,i)=>bits&(1<<i));out.push(evaluate(items,ids,target,x=>evidenceCondition(x,c),'dry AND ('+c.join(' OR ')+')'));}}
return out.filter(x=>x.retained.length).sort((a,b)=>a.remainingExceptions.length-b.remainingExceptions.length||a.uncertainExceptions.length-b.uncertainExceptions.length||RuleEngine.familyCount(b.retained)-RuleEngine.familyCount(a.retained)||b.retained.length-a.retained.length||a.result.unresolved.length-b.result.unresolved.length||a.result.unclassified.length-b.result.unclassified.length||a.label.length-b.label.length||a.label.localeCompare(b.label));}

return {categories,evidenceCondition,partition,evaluate,candidates};})();
if(typeof module!=="undefined")module.exports.RuleRepair=RuleRepair;
