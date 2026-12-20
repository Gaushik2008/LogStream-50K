'use strict';
const Engine=(()=>{
 const ROW=30,CAP=60,RETENTION=100000,EVICT=1000;
 function trimCount(total){return total>RETENTION?Math.min(total,EVICT+total-RETENTION):0}
 function range(top,height,total){let start=Math.max(0,Math.floor(top/ROW)-5);start=Math.min(start,Math.max(0,total-1));return {start,end:Math.min(total,start+Math.min(CAP,Math.ceil(height/ROW)+11)),offset:start*ROW}}
 function matcher(q,regex){if(!q)return null;if(regex){if(q.length>120)throw Error('Regex too long');return new RegExp(q,'i')}return new RegExp(q.replace(/[.*+?^${}()|[\]\\]/g,'\\$&'),'i')}
 function highlightRanges(line,re){if(!re)return [];const global=new RegExp(re.source,re.flags.includes('g')?re.flags:re.flags+'g');return Array.from(line.matchAll(global)).filter(m=>m[0].length).map(m=>[m.index,m.index+m[0].length])}
 function jump(indices,current,d){if(!indices.length)return -1;let lo=0,hi=indices.length;while(lo<hi){const m=(lo+hi)>>1;if(indices[m]<current||(d>0&&indices[m]===current))lo=m+1;else hi=m}return d>0?indices[lo%indices.length]:indices[(lo-1+indices.length)%indices.length]}
 function anchorIndex(list,id){let lo=0,hi=list.length;while(lo<hi){const m=(lo+hi)>>1;if(list[m].id<id)lo=m+1;else hi=m}return Math.min(lo,Math.max(0,list.length-1))}
 return {ROW,CAP,RETENTION,EVICT,trimCount,range,matcher,highlightRanges,jump,anchorIndex};
})();if(typeof module!=='undefined')module.exports=Engine;
