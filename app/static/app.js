"use strict";
const $=id=>document.getElementById(id);
const paths={"/":"home","/knowbase":"knowbase","/agentflow":"agentflow","/hirelens":"hirelens"};
const route=paths[location.pathname]||"home";
document.querySelectorAll(".view").forEach(v=>v.classList.toggle("hidden",v.id!==route));
document.querySelectorAll(".nav-link").forEach(a=>{const active=a.dataset.route===route;a.classList.toggle("active",active);if(active)a.setAttribute("aria-current","page")});
$("crumb").textContent={home:"Overview",knowbase:"KnowBase",agentflow:"AgentFlow",hirelens:"HireLens"}[route];
document.title=$("crumb").textContent+" · Applied AI";
let mistral=false, docs=[], toastTimer;
async function init(){
  try{
    const h=await request("/api/health");
    mistral=h.mistral_configured;
    $("api-dot").classList.add("ok");
    $("api-status").textContent="API online";
    if(mistral)$("mode-tag").innerHTML="<i></i>Mistral ready";
  }catch(err){$("api-status").textContent="API unavailable";}
  document.querySelectorAll(".mode-select").forEach(s=>{if(!mistral)s.querySelector('[value="mistral"]').disabled=true;});
}
async function request(url,opt={}){
  const r=await fetch(url,opt);
  let data;try{data=await r.json()}catch{throw Error("Server returned an invalid response.")}
  if(!r.ok){let d=data.detail;if(Array.isArray(d))d=d.map(x=>x.msg).join("; ");throw Error(d||"Request failed.")}
  return data;
}
const post=(url,body)=>request(url,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(body)});
function elem(tag,text,classname){const n=document.createElement(tag);if(text!=null)n.textContent=text;if(classname)n.className=classname;return n;}
function toast(message){$("toast").textContent=message;$("toast").classList.remove("hidden");clearTimeout(toastTimer);toastTimer=setTimeout(()=>$("toast").classList.add("hidden"),4200)}
function busy(btn,value){btn.disabled=value;btn.dataset.original ||= btn.textContent;btn.textContent=value?"Working…":btn.dataset.original}
function begin(id,text){const out=$(id);out.className="result-area";out.replaceChildren(elem("div",text,"loading"));return out;}
function error(out,e){out.className="result-area";out.replaceChildren(elem("div",e.message||String(e),"error"))}
function output(text){return elem("div",text,"output-text")}
function sub(text){return elem("h3",text,"subheading")}
function chip(text,style=""){return elem("span",text,"chip "+style)}
function chips(items,style=""){const wrap=elem("div",null,"chip-wrap");for(const x of items)wrap.append(chip(x,style));return wrap}
function list(items){const ul=elem("ul",null,"note-list");items.forEach(x=>ul.append(elem("li",x)));return ul}
function meta(...labels){const d=elem("div",null,"result-meta");labels.forEach(x=>d.append(chip(x)));return d}
function confirmProvider(mode){
  return mode!=="mistral" || (mistral&&confirm("Mistral mode will send the submitted documents or notes to the configured external model API. Continue?"));
}
async function extractFile(file){const data=new FormData();data.append("file",file);return request("/api/extract",{method:"POST",body:data})}
function renderFiles(){
  const out=$("source-list");out.replaceChildren();
  if(!docs.length){out.append(elem("span","No documents uploaded","muted"));return}
  docs.forEach((d,i)=>{
    const row=elem("div",null,"file-row");
    row.append(elem("span","▤"),elem("span",d.name+" · "+d.text.length.toLocaleString()+" chars"));
    const remove=elem("button","Remove");remove.type="button";remove.setAttribute("aria-label","Remove "+d.name);
    remove.onclick=()=>{docs.splice(i,1);renderFiles()};row.append(remove);out.append(row);
  });
}
$("rag-file").onchange=async e=>{
  for(const f of e.target.files){
    if(docs.length>=8){toast("Maximum 8 sources.");break}
    try{docs.push(await extractFile(f));renderFiles()}catch(err){toast(f.name+": "+err.message)}
  }
  e.target.value="";
};
$("rag-add").onclick=()=>{
  const text=$("rag-notes").value.trim();
  if(!text){toast("Paste some source text first.");return}
  if(docs.length>=8){toast("Maximum 8 sources.");return}
  docs.push({name:"Pasted source "+(docs.length+1),text:text.slice(0,130000)});$("rag-notes").value="";renderFiles();
};
$("rag-demo").onclick=()=>{
  docs=[{name:"Customer Support Policy.txt",text:"Support policy. Standard support is available Monday through Friday, from 9 AM to 6 PM. Critical outages must be reported through the emergency support form. The first response target is two business hours for standard tickets and 30 minutes for critical incidents. Refunds can be requested within 14 days of the original purchase. For refunds, provide the invoice number and original payment method."},
  {name:"Knowledge Base FAQ.txt",text:"New team members must enable multi-factor authentication before accessing the dashboard. Reset passwords through the account portal. Administrators can assign roles to workspace members. All access requests are reviewed by the IT support team."}];
  renderFiles();$("rag-question").value="What is the response time for critical incidents?";
  toast("Sample knowledge sources loaded.");
};
$("rag-run").onclick=async()=>{
  const btn=$("rag-run");const question=$("rag-question").value.trim(),mode=$("rag-mode").value;
  if(!docs.length||question.length<2){toast("Add a source and enter a question.");return}
  if(!confirmProvider(mode))return;
  const out=begin("rag-result","Finding supporting passages…");busy(btn,true);
  try{
    const r=await post("/api/rag",{documents:docs,question,k:4,backend:$("rag-backend").value,mode});
    out.replaceChildren(meta(r.chunks+" indexed chunks",r.citations.length+" sources",r.mode==="local"?"Local extractive":"Mistral synthesis"),output(r.answer));
    if(r.citations.length){out.append(sub("Supporting evidence"));r.citations.forEach(c=>{
      const row=elem("details",null,"citation");row.append(elem("summary","["+c.id+"] "+c.source+" · chunk "+c.chunk),elem("p",c.excerpt));
      const scoreLabel=r.backend==="tfidf"?"Cosine similarity":"FAISS distance";
      row.append(elem("p",scoreLabel+": "+c.score.toFixed(4)),output(c.text));out.append(row);
    })}
  }catch(e){error(out,e)}finally{busy(btn,false)}
};
$("agent-demo").onclick=()=>{
  $("agent-task").value="Outline a plan to launch an internal AI helpdesk pilot.";
  $("agent-notes").value="Pilot audience: 25 employees from the operations team.\nUse existing helpdesk documentation as the only approved information source.\nSuccess targets: measure answer helpfulness and unanswered questions.\nRun a two-week pilot.\nEscalate unresolved queries to a human support specialist.\nAvoid storing personal data in logs.";
  toast("Sample workflow loaded.");
};
$("agent-run").onclick=async()=>{
  const btn=$("agent-run");const task=$("agent-task").value.trim(),notes=$("agent-notes").value.trim(),mode=$("agent-mode").value;
  if(task.length<3){toast("Enter a task first.");return}
  if(!confirmProvider(mode))return;
  const out=begin("agent-result","Running the four stages…");busy(btn,true);
  try{
    const r=await post("/api/agents",{task,notes,mode});
    out.replaceChildren(meta(r.stages.length+" stages",r.mode==="local"?"Deterministic mode":"Mistral agents"));
    r.stages.forEach((s,i)=>{
      const row=elem("details",null,"stage-card");
      row.append(elem("summary",(i+1)+". "+s.role+" · complete"),elem("small",s.description),elem("pre",s.output));if(i===0)row.open=true;out.append(row)
    });
    out.append(sub("Final deliverable"),output(r.result));
    const copy=elem("button","Copy deliverable","btn secondary small");copy.style.marginTop="10px";
    copy.onclick=async()=>{try{await navigator.clipboard.writeText(r.result);toast("Copied.")}catch{toast("Copy is unavailable in this browser.")}};out.append(copy);
  }catch(e){error(out,e)}finally{busy(btn,false)}
};
$("hire-file").onchange=async e=>{
  if(!e.target.files.length)return;
  try{const f=await extractFile(e.target.files[0]);$("resume-text").value=f.text;toast("Resume text extracted.")}catch(err){toast(err.message)}
  e.target.value="";
};
$("hire-demo").onclick=()=>{
  $("resume-text").value="Sample candidate — AI/ML Graduate\nPython, SQL, Java, Git, React, TensorFlow\nDeveloped a RAG chatbot using LlamaIndex and Mistral.\nBuilt a computer vision project in Python using TensorFlow.\nInternship: Azure Machine Learning.\n";
  $("jd-text").value="Junior AI Engineer\nWe seek Python, SQL, FastAPI, Git, Docker, RAG, LLMs, LlamaIndex and Azure experience. Exposure to embeddings and vector search is preferred. Good communication skills.";
  toast("Sample candidate and job loaded.");
};
$("hire-run").onclick=async()=>{
  const btn=$("hire-run");const resume=$("resume-text").value.trim(),jd=$("jd-text").value.trim(),mode=$("hire-mode").value;
  if(resume.length<10||jd.length<10){toast("Paste both the resume and job description.");return}
  if(!confirmProvider(mode))return;
  const out=begin("hire-result","Comparing recognized skills…");busy(btn,true);
  try{
    const r=await post("/api/hire",{resume,jd,mode});
    const summary=elem("div",null,"score-card"),donut=elem("div",null,"score-donut");
    donut.style.setProperty("--score",r.score??0);donut.append(elem("strong",r.score===null?"N/A":r.score+"%"));
    const desc=elem("div",null,"score-detail");desc.append(elem("h3","Recognized skill coverage"),elem("p",r.matched.length+" of "+r.recognized.length+" detected skills matched."),elem("p",r.note));summary.append(donut,desc);
    out.replaceChildren(summary,sub("Matched skills"));
    out.append(r.matched.length?chips(r.matched.map(x=>x.skill),"match-chip"):elem("p","No recognized skills matched.","muted"));
    out.append(sub("Skill gaps"),r.missing.length?chips(r.missing,"missing-chip"):elem("p","No missing recognized skills.","muted"));
    if(r.matched.length){out.append(sub("Resume evidence"));r.matched.forEach(s=>{
      const b=elem("div",null,"evidence");b.append(elem("strong",s.skill),elem("p",s.evidence||"Keyword found in extracted text."));out.append(b)
    })}
    out.append(sub("Improvement actions"),list(r.suggestions));
    if(r.questions.length)out.append(sub("Interview practice"),list(r.questions));
    if(r.coaching)out.append(sub("Mistral coaching"),output(r.coaching));
  }catch(e){error(out,e)}finally{busy(btn,false)}
};
init();
