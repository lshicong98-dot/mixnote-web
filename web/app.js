// 研发：主流程。合并规则在 merge()
const $=id=>document.getElementById(id), esc=s=>String(s??"").replace(/[&<>"']/g,c=>"&#"+c.charCodeAt(0)+";");
const load=(k,d)=>{try{return JSON.parse(localStorage.getItem(k))??d}catch{return d}}, keep=(k,v)=>{try{localStorage.setItem(k,JSON.stringify(v))}catch{}};
let lib=load("mx_lib",[]), S=load("mx_draft",null), paused=false;
const fmt=i=>`${esc(i.name)} ${i.amount??""}${esc(i.unit)}${i.todo?"（"+esc(i.todo)+"）":""}`;
const list=a=>a.map(i=>"<div>"+fmt(i)+"</div>").join("")||"空";
const mine=name=>lib.find(r=>r.name==="我的"+name||r.ref===name);
function start(type,key){
  let r=type==="own"?lib.find(x=>x.id===key):null, c=type==="classic"?CLASSICS.find(x=>x.id===key):null;
  if(c) r=mine(c.name_zh);
  const last=r?.versions.at(-1);
  S={id:r?.id,name:r?.name??(c?"我的"+c.name_zh:""),ref:r?.ref??c?.name_zh,base:last?.ingredients??c?.ingredients??[],logs:[],score:0,note:""}; paused=false; render();
}
async function say(){
  const text=$("say").value.trim(); if(!text||paused)return;
  const p=await parseVoice(text); $("say").value="";
  if(p.matched_recipe_name&&!S.id&&!S.ref&&!S.logs.length){
    const r=mine(p.matched_recipe_name), c=CLASSICS.find(x=>x.name_zh===p.matched_recipe_name);
    Object.assign(S,{id:r?.id,name:r?.name??"我的"+c.name_zh,ref:c.name_zh,base:r?.versions.at(-1).ingredients??c.ingredients});
  }
  if(p.control_cmd==="pause")paused=true;
  if(p.control_cmd==="undo_last"){const l=S.logs.findLast(l=>!l.off); if(l)l.off=true}
  S.logs.push(...p.changes.map(c=>({...c,raw:text})));
  if(p.score)S.score=p.score; if(p.taste_note)S.note=p.taste_note;
  render(p.intent_type==="noise"?"已忽略无关内容":"");
  if(p.control_cmd==="finish") $("name").focus();
}
function save(){
  let r=lib.find(x=>x.id===S.id);
  if(!r){r={id:Date.now(),ref:S.ref,versions:[]};lib.push(r)}
  r.name=$("name").value.trim()||r.name||"未命名配方_"+String(lib.length).padStart(3,"0");
  r.versions.push({ingredients:merge(S.base,S.logs),score:+$("score").value,note:S.note,logs:S.logs});
  keep("mx_lib",lib); S=null; render("已保存");
}
function render(msg=""){
  keep("mx_draft",S);
  if(!S){$("app").innerHTML=`<p>${msg}</p><button class="main" onclick="start('blank')">新建空白记录</button>
    <h3>经典配方参考</h3>${CLASSICS.map(c=>`<div class="card"><b>${c.name_zh}</b><div>${list(c.ingredients)}</div><button onclick="start('classic','${c.id}')">以此开始试调</button></div>`).join("")}
    <h3>我的配方库</h3>${lib.map(r=>`<div class="card"><b>${esc(r.name)}</b> V${r.versions.length}　${r.versions.at(-1).score||"-"} 分<div>${list(r.versions.at(-1).ingredients)}</div><details><summary>历史版本</summary>${r.versions.map((v,i)=>`<p>V${i+1}</p>${list(v.ingredients)}`).join("")}</details><button onclick="start('own',${r.id})">继续改良</button></div>`).join("")||"还没有配方，先记一杯。"}`;return}
  $("app").innerHTML=`<button onclick="S=null;render()">放弃并返回</button><p>${msg}</p><div class="cols">
  <div class="card"><h3>基准配方</h3>${list(S.base)}</div>
  <div class="card"><h3>记录</h3>${S.logs.map((l,i)=>`<div class="${l.off?"off":""}">${esc(l.ingredient)} ${l.action} <input style="width:70px" type="number" value="${l.amount??""}" onchange="S.logs[${i}].amount=this.value===''?null:+this.value;render()">${esc(l.unit)} <button onclick="S.logs[${i}].off=!S.logs[${i}].off;render()">${l.off?"恢复":"撤销"}</button></div>`).join("")}
    <p><input id="say" placeholder="打字模拟口述" ${paused?"disabled":""} onkeydown="if(event.key==='Enter'&&!event.isComposing)say()"> <button onclick="say()">发送</button> <button onclick="paused=!paused;render()">${paused?"继续":"暂停"}</button></p></div>
  <div class="card"><h3>合成配方</h3>${list(merge(S.base,S.logs))}<p><input id="name" placeholder="名称（可不填）" value="${esc(S.name)}"></p>
    <p>评分 <input id="score" type="number" min="0" max="5" value="${S.score}"></p><button class="main" onclick="save()">保存</button></div></div>`;
  if(!paused)$("say").focus();
}
fetch("../data/classic_recipes.json").then(r=>r.json()).then(d=>{window.CLASSICS=d;render()})
  .catch(()=>$("app").textContent="读不到经典酒数据。请在仓库根目录运行 python3 -m http.server，再打开 /web/");
