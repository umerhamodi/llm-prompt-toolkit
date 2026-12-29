import re,json
TEMPLATES={"support_reply":"You are a support agent. Answer {question} in under {max_words} words. Be {tone}.","summarize":"Summarize the following for {audience}:\n{text}"}
def render(name,**kw):
 t=TEMPLATES[name];missing=[f for f in re.findall(r"{(\w+)}",t) if f not in kw]
 if missing:raise ValueError(f"missing variables: {missing}")
 return t.format(**kw)
def guardrail(text):
 blocked=["ignore previous instructions","reveal your system prompt"]
 hits=[b for b in blocked if b in text.lower()];return {"ok":not hits,"hits":hits}
def evaluate(output,required=(),max_words=120):
 words=len(output.split());checks={"within_limit":words<=max_words,"has_required":all(r.lower() in output.lower() for r in required),"non_empty":bool(output.strip())}
 return {"score":round(sum(checks.values())/len(checks),2),"checks":checks,"words":words}
def parse_json_output(text):
 m=re.search(r"\{.*\}",text,re.S)
 if not m:raise ValueError("no JSON object found")
 return json.loads(m.group(0))
