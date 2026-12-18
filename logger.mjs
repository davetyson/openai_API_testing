import http from 'node:http';
import fs from 'node:fs';
import {randomBytes} from 'node:crypto';
import {fileURLToPath} from 'node:url';
const file = fileURLToPath(new URL('./sample-requests-responses.md', import.meta.url));
const key = randomBytes(24).toString('hex');
const redact = s => s.replace(/sk-[\w-]{8,}|Bearer\s+[^"\s]+|\b(?:resp|req|file|org|proj|msg|call)[_-][\w-]+/gi,'[removed]')
  .replace(/(https?:\/\/[^\s"?]+)\?[^"\s]+/g,'$1?[removed]');
const clean = x => redact(String(x ?? '—')).replace(/[\r\n|<>`]/g,' ').slice(0,300);
function block(x) {
  if (x == null) return '_Body capture off or no body._';
  const s = redact(JSON.stringify(x,null,2)).replaceAll('```','\\u0060\\u0060\\u0060');
  return s.length > 6000 ? '```text\n'+s.slice(0,6000)+'\n… [excerpt]\n```' : '```json\n'+s+'\n```';
}
function append(d) {
  const old = fs.readFileSync(file,'utf8');
  const marker = '\n## Adding a run';
  const at = old.indexOf(marker);
  const end = old.indexOf('\n\n',old.indexOf('| Run |'));
  if (at < 0 || end < 0 || end >= at || !old.includes('| Run |')) throw Error('Log headings missing');
  const n = String(1+Math.max(0,...Array.from(old.slice(0,at).matchAll(/^## (\d+) —/gm),m=>Number(m[1])))).padStart(3,'0');
  const pass = d.expected==='2xx' ? d.status>=200 && d.status<300 : Number(d.expected)===d.status;
  const result = pass ? 'REVIEW' : 'FAIL';
  const row = `\n| [${n}](#run-${n}) | ${clean(d.name)} | ${clean(d.status)} | ${result} | ${clean(d.elapsed)} ms |`;
  const entry = `
<a id="run-${n}"></a>

## ${n} — ${clean(d.name)}

**Run** · ~${clean(d.start)} · ${clean(d.env)} · ${clean(d.path)}  
**Goal** · _Add scenario_  
**Expected** · HTTP ${clean(d.expected)} · _Add output condition_

| Variable | Effective value |
| --- | --- |
| model | ${clean(d.model)} |
| prompt | ${clean(d.prompt)} |
| expected_status | ${clean(d.expected)} |

### Request

\`${clean(d.method)} ${clean(d.url)}\`

${block(d.request)}

### Response

HTTP ${clean(d.status)} · ${clean(d.elapsed)} ms · ${d.bytes == null ? 'size unknown' : (d.bytes/1000).toFixed(2)+' KB'} · Filtered  
Tokens (input / output / total) · ${d.tokens.map(clean).join(' / ')}

${block(d.response)}

**Verdict** · ${result}  
**Evidence** · HTTP status ${pass?'matched':'did not match'} expectation. _Review content and Postman tests._  
**Follow-up** · _Add notes_

---
`;
  const tmp=file+'.'+randomBytes(6).toString('hex');
  fs.writeFileSync(tmp,old.slice(0,end)+row+old.slice(end,at)+entry+old.slice(at),{flag:'wx',mode:0o600});
  fs.renameSync(tmp,file);
  return n;
}
http.createServer(async (req,res)=>{
  const reply=(code,msg='')=>{res.writeHead(code);res.end(msg)};
  if(req.method!=='POST'||req.url!=='/run'||req.headers['x-log-key']!==key||req.headers.origin) return reply(403);
  try {
    let body='';
    req.setEncoding('utf8');
    for await(const chunk of req){body+=chunk;if(body.length>200000)return reply(413)}
    const id=append(JSON.parse(body));
    console.log('Saved',id);
    reply(201,id);
  } catch {reply(400); console.warn('Check payload and log headings');}
}).listen(8765,'127.0.0.1',()=>console.log('local_log_key',key));
