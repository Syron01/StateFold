"""StateFold UI — Bold Editorial Testing Playground (English, Midnight Dock)."""

STUDIO_HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>StateFold.</title>
<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='6' fill='%230D1424'/%3E%3Cpath d='M8 10h16M8 16h11M8 22h7' stroke='%23F1F5FF' stroke-width='2.8' stroke-linecap='round'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo+Black&family=Plus+Jakarta+Sans:wght@600;700;800&family=Space+Mono:wght@700&display=swap" rel="stylesheet">
<style>
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}

:root{
  --paper:#E0E3E9;
  --paper-hi:#ECEFF4;
  --ink:#111726;
  --ink-2:#323B4E;
  --ink-3:#5E687D;
  --rule:#1E273B;
  --rule-soft:rgba(17,23,38,0.16);

  /* Midnight Accent Palette (replacing yellow/ochre) */
  --midnight-0:#0A101E;
  --midnight-1:#111B30;
  --midnight-2:#1A2847;
  --midnight-ink:#F2F6FF;
  --ice:#7CC4FF;
  --crimson:#9B233C;

  /* Semantic ADD / DROP diff tones */
  --add-bg:rgba(18,107,60,0.13);
  --add-ink:#0F5C33;
  --drop-bg:rgba(155,35,60,0.13);
  --drop-ink:#9B233C;

  --display:'Archivo Black',Impact,sans-serif;
  --sans:'Plus Jakarta Sans',-apple-system,BlinkMacSystemFont,sans-serif;
  --mono:'Space Mono',ui-monospace,monospace;
}

html,body{
  height:100%;
  width:100%;
  overflow:hidden;
  background-color:var(--paper);
  background-image:
    radial-gradient(rgba(17,23,38,0.04) 1px, transparent 0),
    linear-gradient(180deg, #E7EAF0 0%, #D9DDE5 100%);
  background-size:16px 16px, 100% 100%;
  color:var(--ink);
  font-family:var(--sans);
  font-size:15px;
  font-weight:700;
  line-height:1.48;
  -webkit-font-smoothing:antialiased;
}

.page{
  height:100vh;
  width:100%;
  display:flex;
  flex-direction:column;
  overflow:hidden;
}

/* 1. Bold Clean Hero Header (no mascot, crisp logo) */
.hero{
  flex-shrink:0;
  padding:14px 26px 12px;
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:20px;
}
.hero-title{
  display:inline-flex;
  align-items:baseline;
  font-family:var(--display);
  font-size:clamp(34px,3.6vw,50px);
  line-height:0.95;
  letter-spacing:-0.04em;
  color:var(--ink);
  user-select:none;
}
.hero-dot{
  display:inline-block;
  width:0.22em;
  height:0.22em;
  background:var(--midnight-2);
  margin-left:0.06em;
  border-radius:3px;
}

.hero-right{
  display:flex;
  align-items:center;
  gap:12px;
}
.tok-readout{
  display:flex;
  align-items:baseline;
  gap:8px;
  font-family:var(--display);
  font-size:clamp(20px,2.1vw,29px);
  letter-spacing:-0.025em;
  line-height:1;
}
.tok-old{color:var(--ink-3)}
.tok-arr{color:var(--midnight-2);font-family:var(--mono);font-size:0.78em}
.tok-new{color:var(--ink)}

.tag{
  display:inline-flex;
  align-items:center;
  height:30px;
  padding:0 12px;
  border-radius:6px;
  background:var(--midnight-1);
  color:var(--midnight-ink);
  font-family:var(--mono);
  font-size:11.5px;
  font-weight:700;
  letter-spacing:0.04em;
  text-transform:uppercase;
}
.tag.add{background:var(--add-ink);color:#FFF}
.tag.crimson{background:var(--crimson);color:#FFF}
.tag.btn-tag{cursor:pointer;border:none;transition:background .12s, transform .1s}
.tag.btn-tag:hover{background:var(--midnight-2)}
.tag.btn-tag:active{transform:scale(0.97)}

/* 2. Twin Editorial Workspace Cards (1.618fr : 1fr) */
.cards{
  flex:1;
  min-height:0;
  padding:0 26px 14px;
  display:grid;
  grid-template-columns:1.618fr 1fr;
  gap:16px;
}
.card{
  border:1.75px solid var(--rule);
  border-radius:14px;
  background:rgba(255,255,255,0.34);
  box-shadow:0 3px 0 rgba(17,23,38,0.12);
  padding:15px 18px;
  display:flex;
  flex-direction:column;
  gap:11px;
  min-height:0;
  overflow:hidden;
}

/* Query Composer */
.composer{
  flex-shrink:0;
  display:flex;
  align-items:center;
  gap:8px;
  padding:5px 5px 5px 14px;
  border:1.75px solid var(--rule);
  border-radius:10px;
  background:var(--paper-hi);
}
.composer input{
  flex:1;
  min-width:0;
  border:none;
  outline:none;
  background:transparent;
  color:var(--ink);
  font-family:var(--sans);
  font-size:15.5px;
  font-weight:700;
}
.composer input::placeholder{color:var(--ink-3);font-weight:700}
.run-btn{
  height:40px;
  padding:0 22px;
  border:none;
  border-radius:7px;
  background:var(--midnight-0);
  color:var(--midnight-ink);
  font-family:var(--display);
  font-size:13px;
  letter-spacing:0.03em;
  cursor:pointer;
  display:inline-flex;
  align-items:center;
  gap:8px;
  white-space:nowrap;
  transition:background .12s, transform .1s;
}
.run-btn:hover:not(:disabled){background:var(--midnight-2)}
.run-btn:active{transform:scale(0.98)}
.run-btn:disabled{opacity:.5;cursor:not-allowed}
.run-dot{width:7px;height:7px;border-radius:2px;background:var(--ice);display:inline-block}

/* Tab Strip */
.tab-bar{
  flex-shrink:0;
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:8px;
  border-bottom:1.5px solid var(--rule-soft);
  padding-bottom:8px;
}
.tabs{display:flex;gap:6px;flex-wrap:wrap}
.tab{
  height:30px;
  padding:0 12px;
  border-radius:6px;
  border:none;
  background:transparent;
  color:var(--ink-2);
  font-family:var(--mono);
  font-size:11.5px;
  font-weight:700;
  text-transform:uppercase;
  cursor:pointer;
}
.tab:hover{background:rgba(17,23,38,0.08);color:var(--ink)}
.tab.active{background:var(--midnight-1);color:var(--midnight-ink)}
.tab-right{display:flex;align-items:center;gap:6px}

/* Content Panels */
.panel{
  flex:1;
  min-height:0;
  display:flex;
  flex-direction:column;
  gap:10px;
  overflow:auto;
}
.panel.hidden{display:none}
.answer-txt{
  font-size:17px;
  line-height:1.62;
  font-weight:700;
  color:var(--ink);
  white-space:pre-wrap;
  overflow:auto;
}

/* 16 Interactive Sample Questions Grid */
.samples-grid{
  display:grid;
  grid-template-columns:repeat(2,minmax(0,1fr));
  gap:8px;
  overflow-y:auto;
  padding-right:2px;
}
.sample-btn{
  text-align:left;
  border:1.5px solid var(--rule-soft);
  border-radius:8px;
  background:var(--paper-hi);
  color:var(--ink);
  padding:10px 12px;
  cursor:pointer;
  display:flex;
  flex-direction:column;
  gap:4px;
  transition:border-color .12s, background .12s;
}
.sample-btn:hover{border-color:var(--rule);background:#FFF}
.sample-meta{
  font-family:var(--mono);
  font-size:10px;
  font-weight:700;
  color:var(--ink-3);
  text-transform:uppercase;
}
.sample-q{
  font-size:13px;
  font-weight:700;
  line-height:1.35;
  color:var(--ink);
}

.data-area{
  flex:1;
  width:100%;
  min-height:140px;
  resize:none;
  border:1.5px solid var(--rule-soft);
  border-radius:8px;
  background:var(--paper-hi);
  color:var(--ink);
  padding:12px;
  font-family:var(--mono);
  font-size:12px;
  font-weight:700;
  line-height:1.5;
  outline:none;
}
.json-pre{
  flex:1;
  min-height:0;
  overflow:auto;
  border-radius:8px;
  background:var(--midnight-0);
  color:#E6EEFF;
  padding:14px;
  font-family:var(--mono);
  font-size:12px;
  font-weight:700;
  line-height:1.5;
}
.tools-grid{display:flex;flex-wrap:wrap;gap:7px}
.tool-badge{
  height:32px;
  padding:0 12px;
  border-radius:6px;
  background:var(--midnight-1);
  color:var(--midnight-ink);
  font-family:var(--mono);
  font-size:11.5px;
  font-weight:700;
  display:inline-flex;
  align-items:center;
  gap:8px;
  cursor:pointer;
}
.tool-badge.off{opacity:.42;text-decoration:line-through}
.tool-badge button{border:none;background:transparent;color:inherit;cursor:pointer;font-size:14px;font-weight:700}

.inline-row{flex-shrink:0;display:flex;gap:6px}
.small-in{
  flex:1;
  min-width:0;
  height:38px;
  padding:0 12px;
  border:1.5px solid var(--rule-soft);
  border-radius:8px;
  background:var(--paper-hi);
  color:var(--ink);
  font-family:var(--sans);
  font-size:13.5px;
  font-weight:700;
  outline:none;
}
.small-in:focus{border-color:var(--rule)}
.small-btn{
  height:38px;
  padding:0 14px;
  border:1.5px solid var(--rule);
  border-radius:8px;
  background:transparent;
  color:var(--ink);
  font-family:var(--mono);
  font-size:11.5px;
  font-weight:700;
  text-transform:uppercase;
  cursor:pointer;
}
.small-btn:hover{background:var(--midnight-0);color:#FFF}

/* Right Card: Memory State Ledger */
.ledger-head{
  flex-shrink:0;
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:8px;
}
.ledger-title{
  font-family:var(--mono);
  font-size:12.5px;
  font-weight:700;
  letter-spacing:0.06em;
  text-transform:uppercase;
}
.diff-list{
  flex:1;
  min-height:0;
  overflow-y:auto;
  display:flex;
  flex-direction:column;
  gap:7px;
}
.diff-row{
  flex-shrink:0;
  border-radius:8px;
  padding:10px 12px;
  display:flex;
  align-items:flex-start;
  gap:8px;
  font-size:13.5px;
  font-weight:700;
  line-height:1.4;
  transition:max-height .42s cubic-bezier(.22,1,.36,1),
             opacity .3s ease,
             padding .36s ease,
             margin .36s ease,
             transform .36s ease;
  max-height:140px;
  overflow:hidden;
  transform-origin:top center;
}
.diff-sign{font-family:var(--mono);font-weight:700;flex-shrink:0}
.diff-row.is-add{background:var(--add-bg);color:var(--add-ink)}
.diff-row.is-keep{background:rgba(17,23,38,0.07);color:var(--ink)}
.diff-row.is-drop{background:var(--drop-bg);color:var(--drop-ink)}
.diff-row.is-drop .diff-t{text-decoration:line-through}
.diff-row.is-drop.folded{
  max-height:0;
  opacity:0;
  padding-top:0;
  padding-bottom:0;
  margin-top:-7px;
  transform:scaleY(0.7);
}

.err-box{
  display:none;
  padding:8px 12px;
  border-radius:7px;
  background:var(--drop-bg);
  color:var(--drop-ink);
  font-family:var(--mono);
  font-size:12px;
  font-weight:700;
}
.err-box.show{display:block}

/* 3. Deep Midnight Bottom Dock (replacing yellow ochre band) */
.midnight-dock{
  flex-shrink:0;
  background:linear-gradient(90deg, var(--midnight-0) 0%, var(--midnight-1) 50%, var(--midnight-0) 100%);
  border-top:2px solid var(--midnight-2);
  padding:12px 26px;
}
.dock-grid{
  display:grid;
  grid-template-columns:repeat(4,minmax(0,1fr));
  gap:12px;
}
.ds-col{
  text-align:left;
  border:none;
  background:rgba(255,255,255,0.04);
  color:var(--midnight-ink);
  cursor:pointer;
  padding:11px 14px;
  border-radius:9px;
  transition:background .14s, transform .12s;
  display:flex;
  align-items:baseline;
  justify-content:space-between;
  gap:8px;
}
.ds-col:hover{background:rgba(255,255,255,0.1);transform:translateY(-1px)}
.ds-col.active{background:var(--midnight-2)}
.ds-name{font-weight:800;font-size:14.5px;letter-spacing:-0.01em}
.ds-size{font-family:var(--mono);font-size:11.5px;font-weight:700;color:var(--ice)}

::-webkit-scrollbar{width:6px;height:6px}
::-webkit-scrollbar-thumb{background:rgba(17,23,38,0.28);border-radius:6px}

@media (max-width:1020px){
  html,body,.page{height:auto;overflow:auto}
  .cards{grid-template-columns:1fr}
  .samples-grid{grid-template-columns:1fr}
  .dock-grid{grid-template-columns:repeat(2,minmax(0,1fr))}
}
</style>
</head>
<body>
<div class="page">
  <header class="hero">
    <div class="hero-title" aria-label="StateFold">
      <span>StateFold</span><span class="hero-dot"></span>
    </div>

    <div class="hero-right">
      <div class="tok-readout">
        <span class="tok-old" id="tokRaw">68.5K</span>
        <span class="tok-arr">→</span>
        <span class="tok-new" id="tokFold">24 TOK</span>
      </div>
      <span class="tag add" id="tagSave">−99.9%</span>
      <button class="tag btn-tag" onclick="resetSession()">RESET</button>
    </div>
  </header>

  <main class="cards">
    <!-- Left Card: Query + Output / 16 Sample Questions / Massive Data / Tools / JSON -->
    <section class="card">
      <div class="composer">
        <input id="queryInput" placeholder="Ask anything about the 240K+ archive..." onkeydown="if(event.key==='Enter')runFold()">
        <button class="run-btn" id="runBtn" onclick="runFold()"><span class="run-dot"></span>RUN</button>
      </div>

      <div class="err-box" id="errBox"></div>

      <div class="tab-bar">
        <div class="tabs">
          <button class="tab active" id="tAnswer" onclick="setTab('answer')">OUTPUT</button>
          <button class="tab" id="tSamples" onclick="setTab('samples')">QUESTIONS (16)</button>
          <button class="tab" id="tData" onclick="setTab('data')">DATA <span id="dataBadge"></span></button>
          <button class="tab" id="tTools" onclick="setTab('tools')">TOOLS</button>
          <button class="tab" id="tJson" onclick="setTab('json')">JSON</button>
        </div>
        <div class="tab-right">
          <span class="tag" id="mLatency" style="display:none"></span>
          <button class="tag btn-tag" onclick="document.getElementById('fileInput').click()">+ FILE</button>
          <input type="file" id="fileInput" hidden multiple accept=".txt,.md,.json,.log,.py,.js,.ts,.csv,.yaml,.yml" onchange="handleFiles(this.files)">
        </div>
      </div>

      <div class="panel" id="pAnswer">
        <div class="answer-txt" id="foldText"></div>
      </div>

      <div class="panel hidden" id="pSamples">
        <div class="samples-grid" id="samplesGrid"></div>
      </div>

      <div class="panel hidden" id="pData">
        <textarea class="data-area" id="rawDataInput" oninput="syncDataStats()"></textarea>
      </div>

      <div class="panel hidden" id="pTools">
        <div class="tools-grid" id="toolsGrid"></div>
        <div class="inline-row">
          <input class="small-in" id="newToolInput" placeholder="add_tool_name" onkeydown="if(event.key==='Enter')addTool()">
          <button class="small-btn" onclick="addTool()">ADD</button>
        </div>
      </div>

      <div class="panel hidden" id="pJson">
        <pre class="json-pre" id="jsonPre">{}</pre>
      </div>
    </section>

    <!-- Right Card: Live Memory State Ledger -->
    <aside class="card">
      <div class="ledger-head">
        <span class="ledger-title">MEMORY</span>
        <button class="tag crimson btn-tag" id="foldBtn" style="display:none" onclick="toggleDrops()"></button>
      </div>
      <div class="diff-list" id="diffList"></div>
      <div class="inline-row">
        <input class="small-in" id="manualFact" placeholder="+ Add memory fact" onkeydown="if(event.key==='Enter')addFact()">
        <button class="small-btn" onclick="addFact()">ADD</button>
      </div>
    </aside>
  </main>

  <!-- Midnight Bottom Dock: 4 Massive English Archives (220K–280K+ chars) -->
  <footer class="midnight-dock">
    <div class="dock-grid" id="dockGrid"></div>
  </footer>
</div>

<script>
function buildSupportArchive() {
  const parts = [];
  for (let i = 1; i <= 1850; i++) {
    parts.push(`[2026-10-${String((i % 28) + 1).padStart(2, '0')} 09:${String(i % 60).padStart(2, '0')}] TICKET #${10000 + i} | status=closed | tier=starter | region=US-EAST | note=routine invoice receipt delivered automatically.`);
    if (i === 420) parts.push(`[2026-11-02 11:14] TICKET #4821 | customer=Alex Mercer | old_email=alex@oldcorp.io | plan=Pro | monthly_fee=$149 | seats=12`);
    if (i === 910) parts.push(`[2026-11-18 14:32] TICKET #4821 UPDATE | customer=Alex Mercer | new_email=alex@newcorp.ai | old_email=alex@oldcorp.io revoked | plan=Enterprise | monthly_fee=$490 | seats=40`);
    if (i === 1310) parts.push(`[2026-11-24 16:45] REFUND #9904 | customer=Maya Lin | amount=$285 | reason=duplicate_charge | approval=finance_approved | refund_status=pending_payout`);
    if (i === 1640) parts.push(`[2026-11-26 10:05] SLA ESCALATION #7712 | account=Helios Robotics | sla_tier=Platinum | response_target=15min | assigned_csm=Daniel Cho`);
  }
  return parts.join('\n');
}

function buildSecurityArchive() {
  const parts = [];
  for (let i = 1; i <= 2300; i++) {
    parts.push(`[2026-11-27 ${String(i % 24).padStart(2, '0')}:${String(i % 60).padStart(2, '0')}:12] INFO svc=edge-gw-${(i % 6) + 1} req=${50000 + i} latency=${11 + (i % 9)}ms status=200 ok`);
    if (i === 520) parts.push(`[2026-11-27 09:10:04] ALERT svc=ssh-bastion src_ip=103.45.67.89 event=ssh_brute_force failed_attempts=847 target_user=root recommended_tool=block_ip`);
    if (i === 1120) parts.push(`[2026-11-27 09:15:22] AUDIT svc=iam user=deploy-bot old_role=admin new_role=deployer reason=least_privilege_policy`);
    if (i === 1680) parts.push(`[2026-11-27 09:42:18] ALERT svc=vault leaked_key_id=key_live_9918a status=rotated_to_key_live_4402z affected_service=billing-worker`);
    if (i === 2090) parts.push(`[2026-11-27 10:08:51] WARN svc=waf anomaly=credential_stuffing origin_asn=AS49505 blocked_requests=14200 endpoint=/v1/auth/login`);
  }
  return parts.join('\n');
}

function buildBoardArchive() {
  const parts = [];
  for (let i = 1; i <= 1700; i++) {
    parts.push(`[Sprint-${(i % 36) + 1} Log #${i}] Engineering sync: API latency telemetry, routine QA regression passes, and release documentation review completed.`);
    if (i === 380) parts.push(`[Board Decision - Oct] launch_date=May 15 | marketing_budget=$40,000 | pricing=$29/mo | product_lead=Marcus`);
    if (i === 940) parts.push(`[Board Decision - Nov Revision] launch_date moved from May 15 to May 28 | marketing_budget raised to $65,000 | pricing updated to $39/mo | product_lead changed to Elena`);
    if (i === 1340) parts.push(`[Fundraising Plan] seed_target=$1.5M | target_close=July 2026 | primary_market=US and EU B2B AI teams | lead_investor_shortlist=3 funds`);
    if (i === 1580) parts.push(`[Hiring Plan] open_roles=2 systems engineers + 1 design engineer | q1_burn_cap=$48,000/mo | runway=22 months`);
  }
  return parts.join('\n');
}

function buildIncidentArchive() {
  const parts = [];
  for (let i = 1; i <= 2050; i++) {
    parts.push(`[2026-11-26 22:${String(i % 60).padStart(2, '0')}] worker-${(i % 12) + 1} queue_depth=${i % 40} cpu=${22 + (i % 15)}% mem=1.4GB heartbeat=ok`);
    if (i === 640) parts.push(`[2026-11-26 23:04:11] ERROR svc=checkout-api commit=a94f21c exception=TimeoutError root_cause=db_pool_exhausted max_conn=20 p99_latency=14800ms`);
    if (i === 1280) parts.push(`[2026-11-26 23:19:40] HOTFIX commit=d71e88b author=Sarah change=db_pool_max_conn_increased_20_to_120_idle_timeout_30s result=p99_dropped_to_140ms`);
    if (i === 1690) parts.push(`[2026-11-26 23:35:00] POSTMORTEM_ACTION owner=infra-team deadline=2026-12-03 task=deploy_pgbouncer_and_circuit_breaker`);
    if (i === 1940) parts.push(`[2026-11-26 23:50:12] IMPACT_SUMMARY duration=15min failed_checkouts=312 estimated_revenue_delay=$9,400 status=fully_recovered`);
  }
  return parts.join('\n');
}

const DATASETS = [
  {
    id: 'support',
    name: 'Enterprise Support',
    size: '240K',
    domain: 'support',
    tools: ['update_email', 'refund_payment', 'upgrade_plan'],
    build: buildSupportArchive,
    query: "What is Alex Mercer's current email, plan, and monthly fee?",
    preview: {
      raw_tokens: 68500,
      fold_tokens: 24,
      compression_ratio: 2854,
      latency_ms: null,
      output: {
        state: [
          { op: 'DROP', fact: 'Old email: alex@oldcorp.io' },
          { op: 'DROP', fact: 'Old plan: Pro ($149/mo, 12 seats)' },
          { op: 'ADD', fact: 'Current email: alex@newcorp.ai' },
          { op: 'ADD', fact: 'Current plan: Enterprise ($490/mo, 40 seats)' },
          { op: 'ADD', fact: 'Customer: Alex Mercer (#4821)' }
        ],
        fold: "Alex Mercer (#4821) updated his email to alex@newcorp.ai and upgraded to the Enterprise plan at $490/month for 40 seats. The previous email and Pro plan are superseded.",
        decision: { route: 'local_action', tool: 'update_email', confidence: 0.96 }
      }
    }
  },
  {
    id: 'security',
    name: 'Production Security',
    size: '280K',
    domain: 'security',
    tools: ['block_ip', 'revoke_key', 'audit_iam'],
    build: buildSecurityArchive,
    query: 'What is the attacking IP address and what action should be taken?'
  },
  {
    id: 'board',
    name: 'Board & Strategy',
    size: '220K',
    domain: 'general',
    tools: ['update_roadmap', 'notify_team'],
    build: buildBoardArchive,
    query: 'What are the current launch date, marketing budget, pricing, and product lead?'
  },
  {
    id: 'incident',
    name: 'Incident Postmortem',
    size: '250K',
    domain: 'coding',
    tools: ['rollback_deploy', 'open_incident'],
    build: buildIncidentArchive,
    query: 'What was the root cause of the outage and which hotfix commit resolved it?'
  }
];

/* 16 Clickable Testing Questions across all 4 massive archives */
const SAMPLE_QUESTIONS = [
  { ds: 'support', label: 'SUPPORT · 240K', q: "What is Alex Mercer's current email, plan, and monthly fee?" },
  { ds: 'support', label: 'SUPPORT · 240K', q: "What is Maya Lin's refund amount, reason, and current status?" },
  { ds: 'support', label: 'SUPPORT · 240K', q: 'Who is the assigned CSM and SLA response target for Helios Robotics?' },
  { ds: 'support', label: 'SUPPORT · 240K', q: 'Which old details for ticket #4821 were superseded?' },

  { ds: 'security', label: 'SECURITY · 280K', q: 'What is the attacking IP address and how many SSH attempts failed?' },
  { ds: 'security', label: 'SECURITY · 280K', q: 'How did deploy-bot IAM permissions change and why?' },
  { ds: 'security', label: 'SECURITY · 280K', q: 'Which API key leaked, what is the rotated key ID, and which service was affected?' },
  { ds: 'security', label: 'SECURITY · 280K', q: 'Summarize the WAF credential stuffing anomaly and blocked request count.' },

  { ds: 'board', label: 'BOARD · 220K', q: 'What are the current launch date, marketing budget, pricing, and product lead?' },
  { ds: 'board', label: 'BOARD · 220K', q: 'Which October board decisions were overridden in November?' },
  { ds: 'board', label: 'BOARD · 220K', q: 'What is the seed fundraising target, close date, and primary market?' },
  { ds: 'board', label: 'BOARD · 220K', q: 'What are the open hiring roles, Q1 burn cap, and current runway?' },

  { ds: 'incident', label: 'INCIDENT · 250K', q: 'What was the root cause of the outage and which hotfix commit resolved it?' },
  { ds: 'incident', label: 'INCIDENT · 250K', q: 'How much did p99 latency drop after Sarah deployed the hotfix?' },
  { ds: 'incident', label: 'INCIDENT · 250K', q: 'What is the postmortem action item, owner, and deadline?' },
  { ds: 'incident', label: 'INCIDENT · 250K', q: 'How long did the outage last and how many checkouts failed?' }
];

let activeDatasetId = 'support';
let tools = [];
let activeFacts = [];
let lastAdded = [];
let lastDropped = [];
let dropsFolded = false;
let sessionId = null;

function esc(s) {
  return String(s || '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
}
function fmtTok(n) {
  n = Number(n || 0);
  return n >= 1000 ? `${(n / 1000).toFixed(1)}K` : `${Math.round(n)}`;
}
function opText(o) {
  if (!o) return '';
  if (typeof o === 'string') return o.trim();
  return String(o.fact || o.text || o.value || '').trim();
}

function renderDock() {
  document.getElementById('dockGrid').innerHTML = DATASETS.map(ds => `
    <button class="ds-col ${ds.id === activeDatasetId ? 'active' : ''}" onclick="loadDataset('${ds.id}', true)">
      <span class="ds-name">${esc(ds.name)}</span>
      <span class="ds-size">${ds.size}</span>
    </button>
  `).join('');
}

function renderSamples() {
  document.getElementById('samplesGrid').innerHTML = SAMPLE_QUESTIONS.map((item, idx) => `
    <button class="sample-btn" onclick="runSample(${idx})">
      <span class="sample-meta">${esc(item.label)}</span>
      <span class="sample-q">${esc(item.q)}</span>
    </button>
  `).join('');
}

function runSample(idx) {
  const item = SAMPLE_QUESTIONS[idx];
  if (!item) return;
  if (activeDatasetId !== item.ds) {
    loadDataset(item.ds, false);
  }
  document.getElementById('queryInput').value = item.q;
  sessionId = null;
  activeFacts = [];
  setTab('answer');
  runFold();
}

function renderTools() {
  document.getElementById('toolsGrid').innerHTML = tools.map((t, i) => `
    <div class="tool-badge ${t.enabled ? '' : 'off'}" onclick="toggleTool(${i})">
      <span>${esc(t.name)}</span>
      <button onclick="event.stopPropagation();removeTool(${i})">×</button>
    </div>
  `).join('');
}
function toggleTool(i) { tools[i].enabled = !tools[i].enabled; renderTools(); }
function removeTool(i) { tools.splice(i, 1); renderTools(); }
function addTool() {
  const inp = document.getElementById('newToolInput');
  const v = inp.value.trim().replace(/\s+/g, '_');
  if (!v) return;
  if (!tools.some(t => t.name === v)) tools.push({ name: v, enabled: true });
  inp.value = '';
  renderTools();
}

function syncDataStats() {
  const len = document.getElementById('rawDataInput').value.length;
  document.getElementById('dataBadge').textContent = len >= 1000 ? `(${Math.round(len / 1000)}K)` : `(${len})`;
}

function handleFiles(files) {
  Array.from(files || []).forEach(f => {
    const r = new FileReader();
    r.onload = () => {
      const el = document.getElementById('rawDataInput');
      el.value = (el.value ? el.value + '\n\n' : '') + `[${f.name}]\n` + String(r.result || '');
      syncDataStats();
      setTab('data');
    };
    r.readAsText(f);
  });
  document.getElementById('fileInput').value = '';
}

function setTab(name) {
  ['answer', 'samples', 'data', 'tools', 'json'].forEach(k => {
    const cap = k[0].toUpperCase() + k.slice(1);
    document.getElementById('t' + cap).classList.toggle('active', k === name);
    document.getElementById('p' + cap).classList.toggle('hidden', k !== name);
  });
}

function renderLedger(animateFold = false) {
  const list = document.getElementById('diffList');
  const btn = document.getElementById('foldBtn');
  const addSet = new Set(lastAdded);
  const rows = [
    ...lastDropped.map(text => ({ kind: 'drop', text })),
    ...activeFacts.map(text => ({ kind: addSet.has(text) ? 'add' : 'keep', text }))
  ];

  list.innerHTML = rows.map(r => {
    if (r.kind === 'drop') return `<div class="diff-row is-drop ${dropsFolded ? 'folded' : ''}"><span class="diff-sign">−</span><span class="diff-t">${esc(r.text)}</span></div>`;
    if (r.kind === 'add') return `<div class="diff-row is-add"><span class="diff-sign">+</span><span class="diff-t">${esc(r.text)}</span></div>`;
    return `<div class="diff-row is-keep"><span class="diff-sign">·</span><span class="diff-t">${esc(r.text)}</span></div>`;
  }).join('');

  if (lastDropped.length > 0) {
    btn.style.display = 'inline-flex';
    btn.textContent = dropsFolded ? `${lastDropped.length} UNFOLD` : `${lastDropped.length} FOLD`;
  } else {
    btn.style.display = 'none';
  }

  if (animateFold && lastDropped.length > 0) {
    dropsFolded = false;
    btn.style.display = 'inline-flex';
    btn.textContent = '...';
    setTimeout(() => {
      dropsFolded = true;
      document.querySelectorAll('.diff-row.is-drop').forEach(el => el.classList.add('folded'));
      btn.textContent = `${lastDropped.length} UNFOLD`;
    }, 650);
  }
}

function toggleDrops() {
  dropsFolded = !dropsFolded;
  document.querySelectorAll('.diff-row.is-drop').forEach(el => el.classList.toggle('folded', dropsFolded));
  document.getElementById('foldBtn').textContent = dropsFolded ? `${lastDropped.length} UNFOLD` : `${lastDropped.length} FOLD`;
}

function addFact() {
  const inp = document.getElementById('manualFact');
  const v = inp.value.trim();
  if (!v) return;
  if (!activeFacts.includes(v)) { activeFacts.push(v); lastAdded.push(v); }
  inp.value = '';
  renderLedger(false);
}

function applyResult(data, isPreview = false) {
  const out = (data && data.output) || {};
  const ops = Array.isArray(out.state) ? out.state : [];
  const added = ops.filter(o => o && o.op === 'ADD').map(opText).filter(Boolean);
  const dropped = ops.filter(o => o && o.op === 'DROP').map(opText).filter(Boolean);
  lastAdded = added;
  lastDropped = dropped;

  if (isPreview) {
    activeFacts = [...added];
  } else {
    const dSet = new Set(dropped.map(x => x.toLowerCase()));
    activeFacts = activeFacts.filter(f => f && !dSet.has(String(f).toLowerCase()));
    added.forEach(a => {
      const low = a.toLowerCase();
      if (!activeFacts.some(f => String(f).toLowerCase() === low)) activeFacts.push(a);
    });
  }

  const rawT = Number(data.raw_tokens || 1);
  const foldT = Number(data.fold_tokens || 1);
  const savePct = Math.max(0, (1 - foldT / Math.max(1, rawT)) * 100);

  document.getElementById('tokRaw').textContent = fmtTok(rawT);
  document.getElementById('tokFold').textContent = `${fmtTok(foldT)} TOK`;
  document.getElementById('tagSave').textContent = `−${savePct >= 99 ? savePct.toFixed(1) : Math.round(savePct)}%`;

  document.getElementById('foldText').textContent = out.fold || '—';
  const lat = document.getElementById('mLatency');
  if (data.latency_ms != null) {
    lat.style.display = 'inline-flex';
    lat.textContent = `${Math.round(data.latency_ms)} MS`;
  } else {
    lat.style.display = 'none';
  }
  document.getElementById('jsonPre').textContent = JSON.stringify(data, null, 2);

  dropsFolded = false;
  renderLedger(!isPreview && dropped.length > 0);
}

function loadDataset(id, autoRun = false) {
  const ds = DATASETS.find(x => x.id === id);
  if (!ds) return;
  activeDatasetId = id;
  document.getElementById('rawDataInput').value = ds.build();
  syncDataStats();
  tools = (ds.tools || []).map(name => ({ name, enabled: true }));
  renderTools();
  renderDock();
  document.getElementById('queryInput').value = ds.query;

  if (autoRun) {
    sessionId = null;
    activeFacts = [];
    setTab('answer');
    runFold();
  } else if (ds.preview) {
    applyResult(ds.preview, true);
  }
}

async function runFold() {
  const err = document.getElementById('errBox');
  err.classList.remove('show');
  const query = document.getElementById('queryInput').value.trim();
  const ctx = document.getElementById('rawDataInput').value.trim() || query;
  if (!query) return;

  const ds = DATASETS.find(x => x.id === activeDatasetId);
  const btn = document.getElementById('runBtn');
  btn.disabled = true;
  btn.innerHTML = '<span class="run-dot"></span>...';

  try {
    const res = await fetch('/v1/statefold', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        raw_context: ctx,
        query,
        domain: ds ? ds.domain : 'general',
        tools: tools.filter(t => t.enabled).map(t => t.name),
        current_state: activeFacts,
        session_id: sessionId || 'new'
      })
    });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const data = await res.json();
    if (data.session_id) sessionId = data.session_id;
    setTab('answer');
    applyResult(data, false);
  } catch (e) {
    err.textContent = e.message;
    err.classList.add('show');
  } finally {
    btn.disabled = false;
    btn.innerHTML = '<span class="run-dot"></span>RUN';
  }
}

function resetSession() {
  sessionId = null;
  activeFacts = [];
  lastAdded = [];
  lastDropped = [];
  dropsFolded = false;
  renderLedger(false);
}

renderSamples();
loadDataset('support', false);
</script>
</body>
</html>
"""

HTML_UI = STUDIO_HTML
