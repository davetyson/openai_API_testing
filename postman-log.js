// Append to the collection's Scripts > Post-response. Desktop Postman only.
(() => {
  const key = pm.environment.get("local_log_key");
  if (!key || !pm.response) return;
  const resolve = s => pm.variables.replaceIn(s);
  const value = k => pm.variables.get(k);
  const elapsed = pm.response.responseTime;
  const url = resolve(pm.request.url.toString()).split(/[?#]/)[0];
  if (!url.startsWith("https://api.openai.com/v1/")) return;
  let request = null, response = null, bytes = null;
  if (pm.request.body?.mode === "raw") {
    try { request = JSON.parse(resolve(pm.request.body.raw)); }
    catch { request = "[raw body omitted]"; }
  } else if (pm.request.body) request = "[non-JSON body omitted]";
  try { bytes = pm.response.size().body; } catch {}
  const type = pm.response.headers.get("Content-Type") || "";
  if (/json/i.test(type) && (bytes == null || bytes < 1000000)) {
    try { response = pm.response.json(); } catch {}
  }
  const usage = response?.usage || {};
  const details = pm.environment.get("log_details") === "true";
  const data = {
    start: new Date(Date.now() - elapsed).toISOString(),
    env: pm.environment.name, name: pm.info.requestName,
    path: pm.execution?.location?.join?.(" / ") || pm.info.requestName,
    url, method: pm.request.method, status: pm.response.code, elapsed, bytes,
    expected: value("expected_status") || "2xx",
    model: request?.model || response?.model,
    tokens: [usage.input_tokens ?? usage.prompt_tokens, usage.output_tokens ?? usage.completion_tokens, usage.total_tokens],
    prompt: details ? (typeof request?.input === "string" ? request.input : request?.prompt) : undefined,
    request: details ? request : undefined,
    response: details ? (response ?? "[binary, streaming, large or non-JSON response omitted]") : undefined
  };
  pm.sendRequest({
    method: "POST", url: "http://127.0.0.1:8765/run",
    header: {"Content-Type":"application/json","X-Log-Key":key},
    body: {mode:"raw",raw:JSON.stringify(data, (k,v) => {
      if (/authorization|cookie|secret|api[_-]?key|password|access_token|b64_json|image_url/i.test(k)) return "[removed]";
      return typeof v === "string" ? v.slice(0,3000) : v;
    })}
  }, (err,res) => {
    if (err || res.code !== 201) console.warn("Local log failed", err?.message || res.code);
    else console.log("Logged run", res.text());
  });
})();
