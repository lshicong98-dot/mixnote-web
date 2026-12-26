// AI 训练师 + 研发：现在是假解析。接模型时只替换 parseVoice，返回格式不变。
window.parseVoice = async function(text){
  const alias={"青柠汁":"鲜榨青柠汁","单糖浆":"简易糖浆","糖浆":"简易糖浆","朗姆":"白朗姆酒","墨品托":"莫吉托"};
  let t=text; const out={raw_transcript:text,intent_type:"noise",control_cmd:null,matched_recipe_name:null,changes:[],taste_note:null,score:null};
  if(t.includes("墨品托")) t=t.replace("墨品托",alias["墨品托"]);
  const hit=CLASSICS.find(r=>t.includes(r.name_zh)); if(hit) out.matched_recipe_name=hit.name_zh;
  if(/撤/.test(t)) out.control_cmd="undo_last"; else if(/暂停/.test(t)) out.control_cmd="pause"; else if(/结束/.test(t)) out.control_cmd="finish";
  const s=t.match(/([1-5一二三四五])\s*分(?!钟)/); if(s) out.score=Number(s[1])||"一二三四五".indexOf(s[1])+1;
  if(/酸|甜|苦|清爽|好喝|平衡/.test(t)) out.taste_note=text;
  const names=["鲜榨青柠汁","青柠汁","简易糖浆","单糖浆","糖浆","白朗姆酒","朗姆","薄荷叶","苏打水","金酒","金巴利","甜味美思"];
  const n=names.find(x=>t.includes(x)), m=t.match(/(\d+(?:\.\d+)?)\s*(ml|毫升|片|滴)/);
  if(n && !out.control_cmd) out.changes=[{ingredient:alias[n]||n, action:/加到|改成|改到/.test(t)?"set":/去掉|不要/.test(t)?"remove":"add",
    amount:m?(/少/.test(t)?-m[1]:+m[1]):null, unit:m?(m[2]==="毫升"?"ml":m[2]):"适量"}];
  out.intent_type=out.changes.length?"change":out.control_cmd?"control":(out.score||out.taste_note)?"comment":"noise";
  return out;
};
