# Legacy AST census: results and prototype source

**Date:** 6 Dec 2026. **Status:** static analysis [S]. **Environment:** Claude sandbox, Node v22.23.5 using Node's bundled `acorn` 8.16.0 (`--expose-internals`, parse and walk only), Python 3 for post-processing, on a scratch copy of the pinned snapshot `f96535a1d9c10e1f6a95aa979db76d7d0804e8bf` (`AERUNO_HANDOFF/legacy-reference/web`). No Legacy code was executed and no repository script or workflow was run. This is a **prototype**, not the CI job `legacy-census-diff` (U-CEN-1).

## Summary
- Script sources parsed: **74** (every `*.js` under `web/` plus the inline scripts of `index.html` and `v2-kit.html`); parse failures: **0**.
- Functions found that return the prefs object: `pref`, `theme`, `accent` (aliases: `PR`, `window.PR`, `w.PR`, `root.PR`, `APP.prefs`, and any identifier assigned from them or from the object literal stored as `prefs:`).
- Keys written on the prefs object (including through aliases): **45** reported, of which two (`onclick`, `textContent`) are DOM-property false positives from name-based aliasing, leaving **43** real keys: `acc`, `auto`, `bkz`, `bmode`, `body`, `born`, `brain`, `ds`, `fit`, `gls`, `goal`, `gps`, `lbk`, `lrd`, `lvl`, `mvHint`, `nud`, `obz`, `rd`, `rdAp`, `rdOv`, `reps`, `rmt`, `routes`, `schedMap`, `setLog`, `sg`, `skin`, `snd`, `sore`, `spm`, `v2`, `v2Accent`, `v2Fx`, `v2Intro`, `v2Liquid`, `v2LiquidP`, `v2ReduceMotion`, `v2Rst`, `v2Theme`, `voi`, `workoutEdits`, `wtLog`.
- **Written but outside the 40-key whitelist (K) and the six known outside keys (UK01 to UK06):** `schedMap`, `v2Liquid`, `v2LiquidP`, `v2Rst`, `workoutEdits`. `v2Liquid`, `v2LiquidP`, `v2Rst` are new outside keys written only through local aliases; `schedMap` and `workoutEdits` are older-location fallbacks that `loadApp` deletes (`core/sheets-views.js:269`), not live keys.
- **`born` has a writer**: `core/sheets-views.js:266` (`pr.born = Date.now()` on a brand-new install). Part 1's UK06 "no writer found [U]" is withdrawn.
- Whitelist keys with no static writer: `hap`, `exi`, `exAnim`, `nga`, `ncp`, `ap`, `met`, `amo`. They are written by the two dynamic sites below (toggles `PR[k] = ...`), so they are not dead; `exAnim` and `ncp` are written only by the import loop.
- Dynamic write sites (non-literal key): `web/js/core/data-io.js:23`, `web/js/core/sheets-views.js:196` (`data-io.js:23` the restore loop over the whitelist, `sheets-views.js:196` the settings toggles).
- **Plan-level properties written on a plan entry** (`axPlan()` and `APP.plans[x]` aliases): `coach`, `name`, `routes`, `rsum`, `schedMap`, `st`, `swaps`, `workoutEdits`. Of these, `pack()` exports only `plan`, `progress`, `schedMap`, `workoutEdits`, `routes`, `rsum`, `gen`; **`coach`** (`features/coach.js:15`: Smart Week `log`, `owned`, `last.undo`) and `swaps` (`features/swap.js:7`) are persisted but not exported.
- **`localStorage` keys** found: `aryaApp2`, `aryaApp2.bad`, `aryaApp2.bak`, `aryaApp2.bakts`, `aryaApp2.premig`, `aryaLast1`, `aryaOnboardDraft`, `aryaOnboardSkip`, `aryaRun1`, `axHomeMore`, `axLite`, `axLiteAuto`, `axSync`, `axTips`, `axWx`. Keys referenced through a constant defined in another file appeared as unresolved symbols (`?KEY2`, `?LK`, `?OLDK`, `?RK`, `?expr`, `?k`); they were resolved by reading the source: `KEY2` = `aryaApp2`; `RK`, `LK` in `core/lifecycle.js` = `aryaRun1`, `aryaLast1`; `OLDK` = `arya28v1` (old v1 store, `core/state.js`); the `?k` helper calls in `features/appicon.js` = `axIcon`, `axIconMatch`. IndexedDB: `aryafit-lib` (`features/library.js:13`).
- Native SharedPreferences (Java, by reading): `arya_steps`, `arya_voice`, `arya_widget`, `arya_sync` (unchanged from Part 1 AL03 to AL06).

## Findings the census supports
1. UK07 `v2Liquid`, UK08 `v2LiquidP`, UK09 `v2Rst` (new outside keys). 2. UK06 `born` corrected. 3. AL19 `coach`. 4. AL20 `axHomeMore`, AL21 `arya28v1`, AL07 corrected to localStorage `axIcon`/`axIconMatch`. 5. Register size K 40 + UK 9 + AL 21 = 70.

Stateless rows by this census (no prefs, plan-level or storage write in the file): `features/weekly.js` (L18), `core/native-ui.js` (L32). `features/handsfree.js` writes `setLog` (L9 is not stateless).

## Limits
- Name-based aliasing mixes DOM variables named `p`/`e` with prefs aliases, hence the two false positives; a real tool needs scope analysis.
- Constants defined in another file are not resolved (listed above).
- Keys written by code the parser does not see (generated strings, `eval`) would be missed; none was found.
- Java is not parsed; its SharedPreferences names were read by hand.

## Prototype source (`census.js`; run as `node --expose-internals census.js <legacy-reference dir> <out.json>`)

```js
// AST-based census of Legacy persisted-state writers (static analysis only; parses, never executes, Legacy code)
const fs=require('fs'),path=require('path');
const acorn=require('internal/deps/acorn/acorn/dist/acorn');
const walk=require('internal/deps/acorn/acorn-walk/dist/walk');
const ROOT=process.argv[2];
function listFiles(d){let o=[];for(const f of fs.readdirSync(d,{withFileTypes:true})){const p=path.join(d,f.name);if(f.isDirectory())o=o.concat(listFiles(p));else if(/\.(js|html)$/.test(f.name))o.push(p)}return o}
function sources(f){const s=fs.readFileSync(f,'utf8');if(f.endsWith('.js'))return[{code:s,off:0}];const out=[];const re=/<script(?![^>]*\bsrc=)[^>]*>([\s\S]*?)<\/script>/gi;let m;while((m=re.exec(s)))out.push({code:m[1],off:0});return out}
const writes={},reads={},dyn=[],ls={},lsCand={},planW={},appW={},parseFail=[];
const add=(o,k,f,line,kind)=>{(o[k]=o[k]||[]).push(f.replace(ROOT+'/','')+':'+line+(kind?'('+kind+')':''))};
const isPRish=(n,al)=>{ // node refers to the prefs object
  if(!n)return false;
  if(n.type==='Identifier')return n.name==='PR'||al.has(n.name);
  if(n.type==='MemberExpression'&&!n.computed&&n.property.name==='PR')return true;           // w.PR, window.PR, root.PR
  if(n.type==='MemberExpression'&&!n.computed&&n.property.name==='prefs'&&n.object.type==='Identifier'&&n.object.name==='APP')return true;
  if(n.type==='LogicalExpression')return isPRish(n.left,al)||isPRish(n.right,al);
  if(n.type==='ConditionalExpression')return isPRish(n.consequent,al)||isPRish(n.alternate,al);
  if(n.type==='AssignmentExpression')return isPRish(n.right,al);
  if(n.type==='CallExpression'&&n.callee.type==='Identifier'&&prefFns.has(n.callee.name))return true;
  return false};
const isPlanish=(n,al)=>{if(!n)return false;
  if(n.type==='CallExpression'&&n.callee.type==='Identifier'&&n.callee.name==='axPlan')return true;
  if(n.type==='Identifier')return al.has(n.name);
  if(n.type==='MemberExpression'&&n.computed&&n.object.type==='MemberExpression'&&n.object.property&&n.object.property.name==='plans')return true; // APP.plans[x]
  if(n.type==='LogicalExpression')return isPlanish(n.left,al)||isPlanish(n.right,al);
  return false};
const prefFns=new Set();
const files=listFiles(ROOT+'/web');
const parsed=[];
for(const f of files){for(const {code} of sources(f)){let ast;try{ast=acorn.parse(code,{ecmaVersion:2022,sourceType:'script',locations:true,allowReturnOutsideFunction:true})}catch(e){try{ast=acorn.parse(code,{ecmaVersion:2022,sourceType:'module',locations:true})}catch(e2){parseFail.push(f.replace(ROOT+'/','')+': '+e2.message);continue}}parsed.push({f,ast,code})}}
// pass 1: functions that return PR-ish
for(const {ast} of parsed)walk.full(ast,n=>{if((n.type==='FunctionDeclaration'||n.type==='FunctionExpression')&&n.body&&n.body.body){let name=n.id&&n.id.name;walk.full(n.body,m=>{if(m.type==='ReturnStatement'&&m.argument&&isPRish(m.argument,new Set())&&name)prefFns.add(name)})}});
// pass 2 per file: aliases (name-based, per file, iterated to a fixpoint)
for(const {f,ast,code} of parsed){
  const al=new Set(),pal=new Set();
  for(let it=0;it<4;it++)walk.full(ast,n=>{
    if(n.type==='VariableDeclarator'&&n.id.type==='Identifier'&&n.init){if(isPRish(n.init,al))al.add(n.id.name);if(isPlanish(n.init,pal))pal.add(n.id.name)}
    if(n.type==='AssignmentExpression'&&n.left.type==='Identifier'){if(isPRish(n.right,al))al.add(n.left.name);if(isPlanish(n.right,pal))pal.add(n.left.name)}
    if(n.type==='Property'&&!n.computed&&((n.key.name||n.key.value)==='prefs')&&n.value.type==='Identifier')al.add(n.value.name);
    if(n.type==='FunctionDeclaration'||n.type==='FunctionExpression'){ // parameter named pr/p fed from PR-ish call sites is approximated by name 'pr'
    }});
  // string constants for localStorage key resolution
  const consts={};walk.full(ast,n=>{if(n.type==='VariableDeclarator'&&n.id.type==='Identifier'&&n.init&&n.init.type==='Literal'&&typeof n.init.value==='string')consts[n.id.name]=n.init.value;
    if(n.type==='VariableDeclarator'&&n.init&&n.init.type==='ObjectExpression'&&n.id.type==='Identifier'){for(const p of n.init.properties)if(p.value&&p.value.type==='Literal'&&typeof p.value.value==='string')consts[n.id.name+'.'+(p.key.name||p.key.value)]=p.value.value}});
  const keyOf=(m)=>m.computed?(m.property.type==='Literal'?String(m.property.value):null):m.property.name;
  const resolve=a=>{if(!a)return null;if(a.type==='Literal')return String(a.value);if(a.type==='Identifier')return consts[a.name]||('?'+a.name);if(a.type==='MemberExpression'&&a.object.type==='Identifier'&&!a.computed)return consts[a.object.name+'.'+a.property.name]||('?'+a.object.name+'.'+a.property.name);if(a.type==='BinaryExpression')return '?expr';return '?'};
  walk.full(ast,n=>{
    const line=n.loc&&n.loc.start.line;
    if(n.type==='AssignmentExpression'&&n.left.type==='MemberExpression'){
      if(isPRish(n.left.object,al)){const k=keyOf(n.left);if(k===null)dyn.push(f.replace(ROOT+'/','')+':'+line);else add(writes,k,f,line,'assign')}
      if(isPlanish(n.left.object,pal)){const k=keyOf(n.left);if(k)add(planW,k,f,line)}
      if(n.left.object.type==='Identifier'&&n.left.object.name==='APP'){const k=keyOf(n.left);if(k)add(appW,k,f,line)}}
    if(n.type==='UpdateExpression'&&n.argument.type==='MemberExpression'&&isPRish(n.argument.object,al)){const k=keyOf(n.argument);if(k)add(writes,k,f,line,'update')}
    if(n.type==='UnaryExpression'&&n.operator==='delete'&&n.argument.type==='MemberExpression'){if(isPRish(n.argument.object,al)){const k=keyOf(n.argument);if(k)add(writes,k,f,line,'delete');else dyn.push(f.replace(ROOT+'/','')+':'+line+'(delete)')}
      if(isPlanish(n.argument.object,pal)){const k=keyOf(n.argument);if(k)add(planW,k,f,line,'delete')}}
    if(n.type==='MemberExpression'&&isPRish(n.object,al)){const k=keyOf(n);if(k)add(reads,k,f,line)}
    if(n.type==='CallExpression'){const c=n.callee;
      if(c.type==='MemberExpression'&&c.object.type==='Identifier'&&c.object.name==='localStorage'&&/^(getItem|setItem|removeItem)$/.test(c.property.name))add(ls,resolve(n.arguments[0]),f,line,c.property.name);
      if(c.type==='Identifier'&&/^(axLsGet|axLsSet|lsGet|lsSet)$/.test(c.name))add(ls,resolve(n.arguments[0]),f,line,c.name);
      if(c.type==='MemberExpression'&&c.object.type==='Identifier'&&c.object.name==='Object'&&c.property.name==='assign'&&isPRish(n.arguments[0],al))dyn.push(f.replace(ROOT+'/','')+':'+line+'(Object.assign)')}
    if(n.type==='MemberExpression'&&n.object.type==='Identifier'&&n.object.name==='localStorage'&&n.computed)add(ls,resolve(n.property),f,line,'index')
    if(n.type==='Literal'&&typeof n.value==='string'&&/^(ax|arya)[A-Za-z0-9_.]*$/.test(n.value)&&code.includes('localStorage'))add(lsCand,n.value,f,line)
  });
}
const out={parseFail,prefFns:[...prefFns],prWriteKeys:Object.keys(writes).sort(),writes,dynamicWriteSites:dyn,readsNotWritten:Object.keys(reads).filter(k=>!writes[k]).sort(),localStorageKeys:Object.keys(ls).sort(),ls,lsLiteralCandidates:Object.keys(lsCand).sort(),planLevelWrites:planW,appLevelWrites:appW};
fs.writeFileSync(process.argv[3],JSON.stringify(out,null,1));
console.log('files parsed ok:',parsed.length,'parse failures:',parseFail.length);
console.log('prefFns:',out.prefFns.join(','));
console.log('PR write keys ('+out.prWriteKeys.length+'):',out.prWriteKeys.join(' '));
console.log('dynamic PR write sites:',dyn.length);
console.log('read-only keys:',out.readsNotWritten.join(' '));
console.log('localStorage keys:',out.localStorageKeys.join(' '));
console.log('ax/arya literal candidates:',out.lsLiteralCandidates.join(' '));
console.log('plan-level written props:',Object.keys(planW).sort().join(' '));
console.log('APP-level written props:',Object.keys(appW).sort().join(' '));

```
