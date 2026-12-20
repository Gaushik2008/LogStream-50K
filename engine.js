'use strict';
const Engine=(()=>{
 const ROW=30,CAP=60;
 function range(top,height,total){let start=Math.max(0,Math.floor(top/ROW)-5);start=Math.min(start,Math.max(0,total-1));return {start,end:Math.min(total,start+Math.min(CAP,Math.ceil(height/ROW)+11)),offset:start*ROW}}
 function matcher(q,regex){if(!q)return null;if(regex){if(q.length>120)throw Error('Regex too long');return new RegExp(q,'i')}return new RegExp(q.replace(/[.*+?^${}()|[\]\\]/g,'\\$&'),'i')}
 function jump(indices,current,d){if(!indices.length)return -1;if(d>0)return indices.find(i=>i>current)??indices[0];for(let i=indices.length-1;i>=0;i--)if(indices[i]<current)return indices[i];return indices.at(-1)}
 return {ROW,CAP,range,matcher,jump};
})();if(typeof module!=='undefined')module.exports=Engine;
