#!/usr/bin/env node
// P0.11: static-only census. Legacy source is parsed; no Legacy code is loaded or executed.
import { createRequire } from "node:module";
const require = createRequire(import.meta.url);
const args = process.argv.slice(2);
function value(flag, fallback) { const i = args.indexOf(flag); return i >= 0 && args[i + 1] ? args[i + 1] : fallback; }
const has = (flag) => args.includes(flag);
const fs=require("node:fs"), path=require("node:path");
const ROOT=path.resolve(value("--snapshot", "AERUNO_HANDOFF/legacy-reference"));
const REGISTRY_PATH=path.resolve(value("--registry", "docs/census/LEGACY_CENSUS.json"));
const OUTPUT_PATH=value("--output", null);
const CHECK=has("--check");
const ALLOW_OTHER_NODE=has("--allow-untested-node");
const EXPECTED_NODE="22.23.5";
if (CHECK && process.versions.node !== EXPECTED_NODE && !ALLOW_OTHER_NODE) {
  console.error(`legacy-census: expected Node ${EXPECTED_NODE}, got ${process.versions.node}`);
  process.exit(2);
}
if (!fs.existsSync(ROOT) || !fs.existsSync(path.join(ROOT,"web"))) {
  console.error(`legacy-census: pinned Legacy source directory not found: ${ROOT}`); process.exit(2);
}
if (!fs.existsSync(REGISTRY_PATH)) {
  console.error(`legacy-census: registry not found: ${REGISTRY_PATH}`); process.exit(2);
}
// AST-based census of Legacy persisted-state writers (static analysis only; parses, never executes, Legacy code)
const acorn=require('internal/deps/acorn/acorn/dist/acorn');
const walk=require('internal/deps/acorn/acorn-walk/dist/walk');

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











const registry=JSON.parse(fs.readFileSync(REGISTRY_PATH,"utf8"));
const allow=registry.reviewed_scan_allowlist;
const issues=[];
const sorted=(xs)=>[...new Set(xs)].sort();
const diff=(label,actual,expected)=>{
  const a=sorted(actual), e=sorted(expected);
  const missing=e.filter(x=>!a.includes(x)), extra=a.filter(x=>!e.includes(x));
  if(missing.length||extra.length) issues.push(`${label}: missing=[${missing.join(", ")}] extra=[${extra.join(", ")}]`);
};
const rootRel=(p)=>path.relative(ROOT,p).split(path.sep).join("/");
// Preference writes: remove only the two documented DOM-property false positives.
const actualPrefWrites=out.prWriteKeys.filter(k=>!allow.prefs_write_false_positives.includes(k));
diff("prefs write keys",actualPrefWrites,allow.prefs_write_keys);
// Dynamic preference write callsites are separately allow-listed; a new one is a review blocker.
diff("dynamic prefs write sites",out.dynamicWriteSites.map(x=>x.replace(/\(.*\)$/,"")),allow.dynamic_prefs_write_sites);
// Plan-level property writes exclude the four reviewed DOM/name-alias false positives.
const actualPlanKeys=Object.keys(out.planLevelWrites).filter(k=>!allow.plan_level_false_positives.includes(k));
diff("plan-level property writes",actualPlanKeys,allow.plan_level_properties);
// Resolve cross-file constants and reviewed dynamic helpers, preserving the raw symbols in JSON output.
const actualSymbols=out.localStorageKeys.filter(k=>k.startsWith("?"));
const expectedSymbols=Object.keys(allow.local_storage_constant_resolutions).concat(Object.keys(allow.local_storage_dynamic_symbols));
diff("unresolved localStorage symbols",actualSymbols,expectedSymbols);
const resolvedStorage=new Set(out.localStorageKeys.filter(k=>!k.startsWith("?")));
for(const [symbol,key] of Object.entries(allow.local_storage_constant_resolutions)) resolvedStorage.add(key);
for(const [symbol,detail] of Object.entries(allow.local_storage_dynamic_symbols)) {
  const sources=out.ls[symbol]||[];
  const origins=sources.map(x=>x.replace(/\([^)]*\)$/,""));
  diff(`dynamic localStorage callsites ${symbol}`,origins,detail.allowed_callsites||[detail.allowed_callsite]);
  for(const key of detail.resolves_to||[]) resolvedStorage.add(key);
  if(detail.allowed_callsite && !origins.includes(detail.allowed_callsite)) issues.push(`${symbol}: required dynamic storage callsite not found: ${detail.allowed_callsite}`);
}
diff("localStorage keys",[...resolvedStorage],allow.local_storage_keys);
// IndexedDB: discover database literal declarations and require an indexedDB.open consumer.
const indexedNames=new Set(), indexedOpen=[];
for(const {f,code} of parsed) {
  const vars=[...code.matchAll(/\b(?:var|let|const)\s+([A-Za-z_$][\w$]*)\s*=\s*["']([^"']+)["']/g)];
  const constants=new Map(vars.map(m=>[m[1],m[2]]));
  for(const m of code.matchAll(/indexedDB\.open\s*\(\s*(?:["']([^"']+)["']|([A-Za-z_$][\w$]*))/g)) {
    const name=m[1]||constants.get(m[2]); if(name) { indexedNames.add(name); indexedOpen.push(`${rootRel(f)}:${code.slice(0,m.index).split("\n").length}`); }
  }
}
diff("IndexedDB names",[...indexedNames],allow.indexed_db_names);
// Inspect Java SharedPreferences only: constant names must be passed to getSharedPreferences.
const javaRoot=path.join(ROOT,"native","java");
const javaFiles=[];
function walkFiles(dir,ext) { if(!fs.existsSync(dir)) return; for(const e of fs.readdirSync(dir,{withFileTypes:true})) { const p=path.join(dir,e.name); if(e.isDirectory()) walkFiles(p,ext); else if(ext.includes(path.extname(e.name))) javaFiles.push(p); } }
walkFiles(javaRoot,[".java"]);
const prefConstants=new Map(), prefUses=[];
for(const f of javaFiles) {
  const code=fs.readFileSync(f,"utf8");
  for(const m of code.matchAll(/\b(?:static\s+)?final\s+String\s+([A-Z][A-Z0-9_]*)\s*=\s*["']([^"']+)["']/g)) prefConstants.set(m[1],m[2]);
  for(const m of code.matchAll(/getSharedPreferences\s*\(\s*(?:["']([^"']+)["']|([A-Za-z_$][\w$]*))/g)) {
    const name=m[1]||prefConstants.get(m[2]); if(name) prefUses.push({name,source:`${rootRel(f)}:${code.slice(0,m.index).split("\n").length}`});
  }
}
diff("SharedPreferences names",prefUses.map(x=>x.name),allow.shared_preferences_names);
// Ensure the register itself remains complete, unique and correctly numbered.
const reg=registry.registers;
for(const family of ["K","UK","AL"]) {
  const rows=reg[family]||[]; const ids=rows.map(x=>x.id);
  if(ids.length!==registry.expected_counts[family]) issues.push(`${family} register count ${ids.length}, expected ${registry.expected_counts[family]}`);
  if(new Set(ids).size!==ids.length) issues.push(`${family} register contains duplicate IDs`);
}
const total=(reg.K||[]).length+(reg.UK||[]).length+(reg.AL||[]).length;
if(total!==registry.expected_counts.total) issues.push(`register total ${total}, expected ${registry.expected_counts.total}`);
if(out.parseFail.length) issues.push(`JavaScript parse failures: ${out.parseFail.length}`);
const report={
  schema_version:1,
  snapshot:registry.snapshot,
  node_version:process.versions.node,
  acorn_version:process.versions.acorn||"Node-bundled internal Acorn",
  javascript_html_sources_parsed:parsed.length,
  javascript_html_parse_failures:out.parseFail,
  prefs_write_keys:actualPrefWrites,
  dynamic_prefs_write_sites:out.dynamicWriteSites,
  local_storage_keys:[...resolvedStorage].sort(),
  local_storage_unresolved_symbols:actualSymbols.sort(),
  local_storage_dynamic_details:Object.fromEntries(Object.keys(allow.local_storage_dynamic_symbols).map(k=>[k,out.ls[k]||[]])),
  indexed_db_names:[...indexedNames].sort(),
  shared_preferences_names:sorted(prefUses.map(x=>x.name)),
  plan_level_properties:actualPlanKeys,
  plan_level_false_positives:allow.plan_level_false_positives,
  register_counts:{K:reg.K.length,UK:reg.UK.length,AL:reg.AL.length,total},
  status:issues.length?"FAIL":"PASS",
  issues
};
if(OUTPUT_PATH) fs.writeFileSync(path.resolve(OUTPUT_PATH),JSON.stringify(report,null,2)+"\n");
console.log(`legacy-census: ${report.status}`);
console.log(`- Node ${process.versions.node}; JavaScript/inline sources parsed ${parsed.length}; parse failures ${out.parseFail.length}`);
console.log(`- prefs writes ${actualPrefWrites.length}; dynamic prefs sites ${out.dynamicWriteSites.length}; plan properties ${actualPlanKeys.length}`);
console.log(`- localStorage keys ${resolvedStorage.size}; IndexedDB ${[...indexedNames].join(", ")}; SharedPreferences ${sorted(prefUses.map(x=>x.name)).join(", ")}`);
console.log(`- migration register K ${reg.K.length} + UK ${reg.UK.length} + AL ${reg.AL.length} = ${total}`);
if(issues.length) { for(const issue of issues) console.error(`::error::${issue}`); process.exitCode=1; }
else console.log("- No unreviewed persisted-state identifiers or parser failures detected. Legacy source was not executed or modified.");
