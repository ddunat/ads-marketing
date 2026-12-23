// Works out which start times can be booked, from the inspectors' calendar.
// The inspectors are passed in by the automation: {key:{mail:regex,name:regex,travels:bool}}.
// Only free start times leave this file, never names, addresses or who is working.
// Rules: 3 hours between the starts of one inspector's jobs, and a day that already has jobs is
// only offered to people near those jobs. A day without jobs is open to everyone.
export const HOURS=[8,9,10,11,12,13,14,15],GAP=180;
const OFF=/break|leave|holiday|vacation|not available|unavailable|godi[sš]nji|odmor|slobodan|bolovanje/i;
const JOB=/leak|inspection|pci|stage|slab|ppbpi|gas test|cctv|detekcij|pregled|web booking/i,LONG=/sanacij/i;
const local=(iso,tz)=>{const p=Object.fromEntries(new Intl.DateTimeFormat('en-GB',{timeZone:tz,year:'numeric',month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit',hourCycle:'h23'}).formatToParts(new Date(iso)).map(x=>[x.type,x.value]));return{day:`${p.year}-${p.month}-${p.day}`,min:+p.hour*60+ +p.minute}};
export const addDay=(d,n)=>new Date(Date.parse(d+'T12:00Z')+n*864e5).toISOString().slice(0,10);
export function readEvents(items,cfg){
 const out=[];
 for(const e of items){if(e.status=='cancelled')continue;
  const text=[e.summary,e.location].join(' '),mails=(e.attendees||[]).filter(a=>a.responseStatus!='declined').map(a=>a.email).join(' '),
   named=Object.keys(cfg.team).filter(k=>cfg.team[k].mail.test((e.attendees||[]).map(a=>a.email).join(' ')));
  let who=Object.keys(cfg.team).filter(k=>cfg.team[k].mail.test(mails)||cfg.team[k].name.test(e.summary||''));
  const kind=OFF.test(e.summary||'')?'off':LONG.test(text)?'long':JOB.test(text)||e.location?'job':'other';
  if(kind=='other'&&!who.length||kind=='off'&&!who.length)continue;
  const place=[e.location,e.summary,e.description].filter(Boolean);
  if(e.start.date){for(let d=e.start.date;d<e.end.date;d=addDay(d,1))out.push({day:d,from:0,to:1440,who,kind:kind=='job'?'long':kind,area:cfg.area(place,named)});continue}
  const a=local(e.start.dateTime,cfg.tz),b=local(e.end.dateTime,cfg.tz);
  // An entry can run over several days, for example a break written as one long entry.
  for(let d=a.day;d<b.day||d==b.day&&(b.min>0||a.day==b.day);d=addDay(d,1))out.push({day:d,from:d==a.day?a.min:0,to:d==b.day?b.min:1440,who,kind:d==a.day||kind!='job'?kind:'long',area:cfg.area(place,named)})}
 return out}
export function mask(evs,cfg,day,area,team){
 const today=evs.filter(e=>e.day==day),open=today.filter(e=>!e.who.length&&e.kind!='off');
 // Somebody has to be working near this place that day, or nobody has a job at all.
 const jobs=today.filter(e=>e.kind=='job'||e.kind=='long');
 if(jobs.length&&!jobs.some(e=>cfg.near(area,e.area)))return 0;
 return HOURS.reduce((m,h,i)=>{const t=h*60;
  const free=team.filter(k=>today.filter(e=>e.who.includes(k)).every(e=>
   e.kind=='off'||e.kind=='other'?t+GAP<=e.from||t>=e.to:
   e.kind=='job'&&cfg.near(area,e.area)&&Math.abs(e.from-t)>=GAP)).length;
  // A job nobody is assigned to yet still needs one of the inspectors.
  const taken=open.filter(e=>e.kind=='long'||Math.abs(e.from-t)<GAP).length;
  return free>taken?m|1<<i:m},0)}
export const days=(from,n,cfg)=>Array.from({length:n},(_,i)=>addDay(from,i)).filter(d=>cfg.open(d));
export function build(items,cfg,from,n=35){
 const evs=readEvents(items,cfg),ds=days(from,n,cfg),sets=[],idx={},areas={};
 for(const [kind,team] of Object.entries(cfg.kinds))for(const a of cfg.areas){
  const m=ds.map(d=>mask(evs,cfg,d,a,team)),k=m.join();if(!(k in idx)){idx[k]=sets.length;sets.push(m)}(areas[a]??={})[kind]=idx[k]}
 return{at:new Date().toISOString(),hours:HOURS,days:ds,sets,areas}}
// ---- Croatia
const wd=d=>new Date(d+'T12:00Z').getUTCDay(),HOL=['01-01','01-06','05-01','05-30','06-22','08-05','08-15','11-01','11-18','12-25','12-26'];
const REG=[
['otok',/\bbra[cč](?![a-zčćšžđ])|hvar|kor[cč]ul|lastov|mljet|lo[sš]inj|\bcres\b|\brab\b|[sš]olta|ugljan|pa[sš]man|dugi otok|silba|otok vis\b|\bvis,/i],
['zagreb',/zagreb|sesvete|zapre[sš]i|samobor(?!sk)|velika gorica|brezovica|zelina|dugo selo|sv\.? nedelj|sveta nedelj|\b10[0-4]\d{2}\b/i],
['split',/split|ka[sš]tel|solin|podstran|trogir|omi[sš]|makarsk|\b21\d{3}\b/i],
['rijeka',/rijeka|opatij|kastav|vi[sš]kov|kostren|crikvenic|\bkrk\b|\b51\d{3}\b/i],
['osijek',/osijek|[cč]epin|bilje|darda|vi[sš]njevac|\b31\d{3}\b/i],
['istra',/\bistr|\bpul[aeiu]\b|pore[cč]|rovinj|umag|pazin|labin|\b52\d{3}\b/i],
['varazdin',/vara[zž]din|ivanec|\b42\d{3}\b/i],
['zadar',/zadar(?!sk)|privlaka|biograd|\bnin\b|\bpag\b|\b23\d{3}\b/i],
['other',/tisno|murter|[sš]ibenik|petrinj|sisak|koprivnic|karlovac|slavonski brod|bjelovar(?!sk)|dubrovnik|gospi[cć]|vinkovc|[cč]akovec|\b(2[02]|3[2-5]|4[0347]|53)\d{3}\b/i]];
export const HR=team=>({tz:'Europe/Zagreb',team,kinds:{all:Object.keys(team)},areas:['zagreb','split','rijeka','osijek','istra','varazdin','zadar','otok','x'],
 // The town is taken from the address first. An address without a town is Zagreb, unless it belongs to an inspector who travels: then it is unknown.
 area:(p,who)=>{for(const s of p.slice(0,2))for(const [r,re] of REG)if(re.test(s))return r;return who.length&&who.every(k=>team[k].travels)?null:'zagreb'},
 near:(a,b)=>a==b&&b!='other'&&b!='otok',open:d=>wd(d)%6!=0&&!HOL.includes(d.slice(5))});
// ---- Melbourne. PC is {postcode:[lat,lng]}
// SUB is {suburb:postcode}, used when an entry has no postcode.
export const AU=(PC,SUB,team,kinds)=>{const km=(a,b)=>Math.hypot((a[0]-b[0])*111,(a[1]-b[1])*88);return{tz:'Australia/Melbourne',
 team,kinds,areas:Object.keys(PC),
 area:p=>{for(const s of p){const m=(s.match(/\b3\d{3}\b/g)||[]).filter(x=>PC[x]);if(m.length)return m.at(-1)}
  const t=' '+p.slice(0,2).join(' ').toLowerCase().replace(/[^a-z]+/g,' ')+' ';let best=null,at=-1;
  for(const n in SUB){const i=t.lastIndexOf(' '+n+' ');if(i>=0&&i+n.length>at){at=i+n.length;best=SUB[n]}}return best},
 near:(a,b)=>!!PC[a]&&!!PC[b]&&km(PC[a],PC[b])<=25,open:d=>wd(d)%6!=0&&!['12-25','12-26','01-01'].includes(d.slice(5))}};
