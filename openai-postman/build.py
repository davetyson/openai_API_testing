import json,re, pathlib,sys,urllib.request
P=pathlib.Path(__file__).parent
V={'base_url':'https://api.openai.com/v1','api_key':'','admin_api_key':'','organization_id':'','project_id':'','model':'gpt-6.3-astra','embedding_model':'text-embedding-3-small','image_model':'gpt-image-1','speech_model':'gpt-4o-mini-tts','transcription_model':'gpt-4o-mini-transcribe','moderation_model':'omni-moderation-latest','prompt':'Explain HTTP status codes in one sentence.','limit':'20','allow_mutations':'false','allow_admin':'false','expected_status':'','last_request_id':''}
folders={}; seen=set()
def auth(key):return {'type':'bearer','bearer':[{'key':'token','value':'{{'+key+'}}','type':'string'}]}
def event(kind,s):return {'listen':kind,'script':{'type':'text/javascript','exec':s.splitlines()}}
def add(group,method,path,body=None,name=None,capture=None,desc='',query=None,admin=False,form=None,template=False):
 path=re.sub(r'(?<!\{)\{([^{}]+)\}(?!\})',r'{{\1}}',path); path=path.replace('/v1/','/',1) if path.startswith('/v1/') else path
 for k in re.findall(r'\{\{(.*?)\}\}',path):V.setdefault(k,'')
 if capture:V.setdefault(capture,'')
 url='{{base_url}}'+path
 if query:url+='?'+ '&'.join(k+'='+v for k,v in query.items())
 r={'method':method,'url':url,'header':[],'description':desc+'\n\n'+method+' '+path+'\nReference: https://developers.openai.com/api/reference/overview'}
 if admin:r['auth']=auth('admin_api_key')
 if body is not None:r['body']={'mode':'raw','raw':json.dumps(body,indent=2),'options':{'raw':{'language':'json'}}}
 if form:r['body']={'mode':'formdata','formdata':[{'key':k,'type':'file','src':None} if v is None else {'key':k,'type':'text','value':str(v)} for k,v in form.items()]}
 pre=[]
 if admin:pre.append("if (pm.variables.get('allow_admin') !== 'true' || !pm.variables.get('admin_api_key')) { pm.execution.skipRequest(); }")
 if template:pre.append("if (pm.variables.get('allow_schema_templates') !== 'true') { pm.execution.skipRequest(); }")
 tests=[]
 if capture:tests.append("if (pm.response.code >= 200 && pm.response.code < 300) { try { const x=pm.response.json(); if (x.id) pm.environment.set("+json.dumps(capture)+", x.id); } catch(e) {} }")
 item={'name':name or method+' '+path,'request':r,'response':[]}
 if pre or tests:item['event']=([event('prerequest','\n'.join(pre))] if pre else [])+([event('test','\n'.join(tests))] if tests else [])
 folders.setdefault(group,[]).append(item);seen.add((method,path))
def crud(g,p,id,body=None,update=None,methods='CLRD'):
 if 'C' in methods:add(g,'POST',p,body,capture=id,template=body is None)
 if 'L' in methods:add(g,'GET',p)
 if 'R' in methods:add(g,'GET',p+'/{'+id+'}')
 if 'U' in methods:add(g,'POST',p+'/{'+id+'}',update,template=update is None)
 if 'D' in methods:add(g,'DELETE',p+'/{'+id+'}')
add('00 Smoke tests','GET','/models',name='List accessible models')
add('01 Responses','POST','/responses',{'model':'{{model}}','input':'{{prompt}}'},capture='response_id')
for n,b in [('Streaming',{'stream':True}),('Background',{'background':True}),('Continue response',{'previous_response_id':'{{response_id}}'}),('Web search',{'tools':[{'type':'web_search'}]}),('Function calling',{'tools':[{'type':'function','name':'lookup_order','description':'Look up a synthetic order','parameters':{'type':'object','properties':{'order_id':{'type':'string'}},'required':['order_id'],'additionalProperties':False},'strict':True}]}),('Structured output',{'text':{'format':{'type':'json_schema','name':'answer','strict':True,'schema':{'type':'object','properties':{'answer':{'type':'string'}},'required':['answer'],'additionalProperties':False}}}})]:add('01 Responses','POST','/responses',dict(model='{{model}}',input='{{prompt}}',**b),name=n,capture='response_id')
for m,p in [('GET','/responses/{response_id}'),('DELETE','/responses/{response_id}'),('GET','/responses/{response_id}/input_items'),('POST','/responses/{response_id}/cancel')]:add('01 Responses',m,p)
add('01 Responses','POST','/responses/input_tokens',{'model':'{{model}}','input':'{{prompt}}'})
add('01 Responses','POST','/responses/compact',{'model':'{{model}}','input':'{{prompt}}'})
crud('02 Conversations','/conversations','conversation_id',{}, {'metadata':{'source':'postman'}},'CRUD')
crud('02 Conversations','/conversations/{conversation_id}/items','item_id',{'items':[{'type':'message','role':'user','content':'{{prompt}}'}]},methods='CLRD')
add('03 Chat completions','POST','/chat/completions',{'model':'{{model}}','messages':[{'role':'user','content':'{{prompt}}'}]},capture='chat_completion_id')
crud('03 Chat completions','/chat/completions','chat_completion_id',update={'metadata':{'source':'postman'}},methods='LRUD')
add('03 Chat completions','GET','/chat/completions/{chat_completion_id}/messages')
add('04 Embeddings','POST','/embeddings',{'model':'{{embedding_model}}','input':'{{prompt}}'})
add('05 Images','POST','/images/generations',{'model':'{{image_model}}','prompt':'A simple blue circle on white background'})
add('05 Images','POST','/images/edits',form={'model':'{{image_model}}','image':None,'prompt':'Make the background white'})
add('05 Images','POST','/images/variations',form={'model':'dall-e-2','image':None})
add('06 Audio','POST','/audio/speech',{'model':'{{speech_model}}','input':'{{prompt}}','voice':'alloy'})
for p,model in [('transcriptions','{{transcription_model}}'),('translations','whisper-1')]:add('06 Audio','POST','/audio/'+p,form={'model':model,'file':None})
add('07 Moderation','POST','/moderations',{'model':'{{moderation_model}}','input':'{{prompt}}'})
crud('08 Files','/files','file_id',methods='LRD');add('08 Files','POST','/files',form={'file':None,'purpose':'batch'},capture='file_id');add('08 Files','GET','/files/{file_id}/content')
crud('09 Vector stores','/vector_stores','vector_store_id',{'name':'Postman sandbox'}, {'name':'Postman sandbox updated'},'CLRUD')
crud('09 Vector stores','/vector_stores/{vector_store_id}/files','file_id',{'file_id':'{{file_id}}'},methods='CLRD')
add('09 Vector stores','POST','/vector_stores/{vector_store_id}/search',{'query':'{{prompt}}'})
add('09 Vector stores','GET','/vector_stores/{vector_store_id}/files/{file_id}/content')
crud('09 Vector stores','/vector_stores/{vector_store_id}/file_batches','vector_batch_id',{'file_ids':['{{file_id}}']},methods='CR')
add('09 Vector stores','GET','/vector_stores/{vector_store_id}/file_batches/{vector_batch_id}/files');add('09 Vector stores','POST','/vector_stores/{vector_store_id}/file_batches/{vector_batch_id}/cancel')
crud('10 Batches','/batches','batch_id',{'input_file_id':'{{file_id}}','endpoint':'/v1/responses','completion_window':'24h'},methods='CLR');add('10 Batches','POST','/batches/{batch_id}/cancel')
crud('11 Fine tuning','/fine_tuning/jobs','fine_tuning_job_id',{'model':'{{fine_tuning_model}}','training_file':'{{file_id}}'},methods='CLR');V['fine_tuning_model']=''
for p in ['events','checkpoints']:add('11 Fine tuning','GET','/fine_tuning/jobs/{fine_tuning_job_id}/'+p)
for p in ['cancel','pause','resume']:add('11 Fine tuning','POST','/fine_tuning/jobs/{fine_tuning_job_id}/'+p)
crud('12 Models','/models','model_id',methods='LRD')
crud('13 Evals','/evals','eval_id',methods='LRD');crud('13 Evals','/evals/{eval_id}/runs','run_id',methods='LRD');add('13 Evals','GET','/evals/{eval_id}/runs/{run_id}/output_items');add('13 Evals','GET','/evals/{eval_id}/runs/{run_id}/output_items/{output_item_id}')
crud('14 Containers','/containers','container_id',{'name':'postman-sandbox'},methods='CLRD');crud('14 Containers','/containers/{container_id}/files','container_file_id',{'file_id':'{{file_id}}'},methods='CLRD');add('14 Containers','GET','/containers/{container_id}/files/{container_file_id}/content')
add('15 Realtime','POST','/realtime/client_secrets',{'session':{'type':'realtime','model':'gpt-realtime'}})
for p in ['projects','users','invites','admin_api_keys','audit_logs']:add('90 Administration','GET','/organization/'+p,admin=True)
for p in ['completions','embeddings','images','audio_speeches','audio_transcriptions','moderations','vector_stores','code_interpreter_sessions']:add('90 Administration','GET','/organization/usage/'+p,query={'start_time':'{{start_time}}'},admin=True)
V['start_time']='';add('90 Administration','GET','/organization/costs',query={'start_time':'{{start_time}}'},admin=True)
# Optional authoritative expansion: no guessed endpoints, preserve all HTTP operations and schema examples.
if '--full' in sys.argv:
 source=sys.argv[sys.argv.index('--full')+1] if len(sys.argv)>sys.argv.index('--full')+1 else 'https://raw.githubusercontent.com/openai/openai-openapi/main/openapi.json'
 raw=urllib.request.urlopen(source).read() if source.startswith('https://') else pathlib.Path(source).read_bytes();spec=json.loads(raw);(P/'openapi.snapshot.json').write_bytes(raw)
 def resolve(s):
  if '$ref' in s:
   x=spec
   for k in s['$ref'][2:].split('/'):x=x[k.replace('~1','/').replace('~0','~')]
   return x
  return s
 def sample(s,depth=0):
  if depth>12:return None
  s=resolve(s)
  for k in ['example','default','const']:
   if k in s:return s[k]
  if s.get('enum'):return s['enum'][0]
  for k in ['oneOf','anyOf']:
   if s.get(k):return sample(s[k][0],depth+1)
  if s.get('allOf'):
   out={}
   for x in s['allOf']:
    v=sample(x,depth+1)
    if isinstance(v,dict):out.update(v)
   return out
  t=s.get('type'); props=s.get('properties',{})
  if t=='object' or props:return {k:sample(props[k],depth+1) for k in s.get('required',[]) if k in props}
  if t=='array':return [sample(s.get('items',{}),depth+1)]
  return {'string':'REPLACE_ME','integer':1,'number':1,'boolean':False}.get(t)
 for path,ops in spec['paths'].items():
  for method,o in ops.items():
   if method not in ['get','post','put','patch','delete','head','options']:continue
   normalized=re.sub(r'\{([^{}]+)\}',r'{{\1}}',path.removeprefix('/v1') if path.startswith('/v1/') else path)
   if (method.upper(),normalized) in seen:continue
   q={};headers=[]
   for param in ops.get('parameters',[])+o.get('parameters',[]):
    param=resolve(param);k=param['name']
    if param['in']=='query' and param.get('required'):V.setdefault(k,'');q[k]='{{'+k+'}}'
    if param['in']=='header' and param.get('required'):V.setdefault(k,'');headers.append({'key':k,'value':'{{'+k+'}}'})
   content=resolve(o.get('requestBody',{})).get('content',{});body=None;form=None
   if 'application/json' in content:body=sample(content['application/json'].get('schema',{}))
   if 'multipart/form-data' in content:
    s=resolve(content['multipart/form-data'].get('schema',{}));form={k:None if resolve(v).get('format')=='binary' else sample(v) for k,v in s.get('properties',{}).items() if k in s.get('required',[])}
   g='Schema templates / '+(o.get('tags') or ['Other'])[0];add(g,method.upper(),path,body,name=o.get('summary') or o.get('operationId'),desc='Generated schema template; review required fields, permissions and examples before enabling.',query=q,admin='/organization/' in path,form=form,template=True);folders[g][-1]['request']['header'].extend(headers)
V['allow_schema_templates']='false'
pre="""const method=pm.request.method;
if (pm.variables.get('base_url') !== 'https://api.openai.com/v1') { throw new Error('Unexpected API host'); }
if (!['GET','HEAD','OPTIONS'].includes(method) && pm.variables.get('allow_mutations') !== 'true') { pm.execution.skipRequest(); }
for (const [key,header] of [['organization_id','OpenAI-Organization'],['project_id','OpenAI-Project']]) { const v=pm.variables.get(key); if(v) pm.request.headers.upsert({key:header,value:v}); }
const url=pm.variables.replaceIn(pm.request.url.toString());
for (const match of pm.request.url.toString().matchAll(/\\{\\{([^}]+)\\}\\}/g)) { if (!pm.variables.get(match[1])) throw new Error('Fill variable: '+match[1]); }
"""
test="""const expected=pm.variables.get('expected_status');
pm.test('Expected HTTP status',()=>{ if(expected) pm.expect(pm.response.code).to.eql(Number(expected)); else pm.expect(pm.response.code).to.be.within(200,299); });
const rid=pm.response.headers.get('x-request-id'); if(rid) pm.environment.set('last_request_id',rid);
if ((pm.response.headers.get('Content-Type')||'').includes('application/json')) { pm.test('Valid JSON',()=>pm.response.json()); }
"""
c={'info':{'name':'OpenAI API Lab','schema':'https://schema.getpostman.com/json/collection/v2.1.0/collection.json','description':'Sandbox API lab. Read README before enabling mutations. Generated schema templates are opt-in.'},'auth':auth('api_key'),'event':[event('prerequest',pre),event('test',test)],'item':[{'name':k,'item':v} for k,v in folders.items()]}
(P/'OpenAI.postman_collection.json').write_text(json.dumps(c,indent=2));(P/'Sandbox.postman_environment.json').write_text(json.dumps({'name':'OpenAI Sandbox','values':[{'key':k,'value':v,'enabled':True,'type':'secret' if k in ['api_key','admin_api_key'] else 'default'} for k,v in V.items()],'_postman_variable_scope':'environment'},indent=2));print(sum(map(len,folders.values())), 'requests')
