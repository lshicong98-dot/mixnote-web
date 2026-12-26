function merge(base,logs){
  const m=new Map(base.map(i=>[i.name,{...i}]));
  for(const c of logs.filter(l=>!l.off)){
    const o=m.get(c.ingredient);
    if(c.action==="remove") m.delete(c.ingredient);
    else if(!o||c.action==="set") m.set(c.ingredient,{name:c.ingredient,amount:c.amount==null?null:Math.max(0,c.amount),unit:c.amount==null?"适量":c.unit});
    else if(o.unit===c.unit&&o.amount!=null&&c.amount!=null) o.amount=Math.max(0,o.amount+c.amount);
    else o.todo=`${c.amount??""}${c.unit} 待确认`;
  }
  return [...m.values()];
}
if(typeof module!=="undefined")module.exports=merge;
