'use strict';
// Compatible local synthetic replacement: the public brief did not expose a starter download.
const Generator=(()=>{
 const levels=['INFO','DEBUG','INFO','WARN','INFO','ERROR'],messages=['Request completed','Cache lookup','Worker heartbeat','Memory pressure','Session created','Database timeout','Health check','Queue drained','Connection closed'];
 let id=0;function next(){const n=++id;return {id:n,level:levels[n%levels.length],text:messages[n%messages.length]+' · service-'+(n%19)+' · request '+n,time:new Date().toISOString().slice(11,23)}}
 function initial(n=50000){return Array.from({length:n},next)}
 function stream(callback){return setInterval(()=>callback(Array.from({length:5},next)),200)}
 return {initial,stream};
})();
