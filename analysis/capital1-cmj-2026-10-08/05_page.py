import json
import os
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SP=os.path.join(ROOT,'analysis','capital1-cmj-2026-10-08')+os.sep
P=json.load(open(SP+'parts.json'))
HTML=r'''<title>Capital 1 CMJ Profile</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Chivo:wght@400;600;800&family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;1,6..72,400&family=IBM+Plex+Mono:wght@400;500;600&display=swap">
<style>
/* Layout: single measured column on a cool paper plane; lab-sheet masthead, full-width chart cards, roster grid, data appendix. */
:root{
  --plane:#eef1f4; --surface:#fcfcfb; --raise:#f7f8f9;
  --ink:#0d1116; --ink-2:#4b5560; --ink-muted:#858e98;
  --rule:#d5dae0; --grid:#e2e6ea; --axis:#b4bcc4; --quad:rgba(42,120,214,.035);
  --accent:#b07400; --accent-2:#1c5cab;
  --s250:#86b6ef; --s350:#5598e7; --s450:#2a78d6; --s550:#1c5cab; --s700:#0d366b;
  --good:#0ca30c; --crit:#d03b3b;
  --d:"Chivo","Helvetica Neue",Arial,sans-serif;
  --b:"Newsreader",Georgia,"Times New Roman",serif;
  --m:"IBM Plex Mono",ui-monospace,SFMono-Regular,Menlo,monospace;
}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){
  --plane:#0b0d10; --surface:#171a1d; --raise:#1e2227;
  --ink:#eef1f4; --ink-2:#b4bcc4; --ink-muted:#858e98;
  --rule:#2b3036; --grid:#262b30; --axis:#3c4349; --quad:rgba(57,135,229,.06);
  --accent:#e0a83c; --accent-2:#6da7ec;
  --s250:#184f95; --s350:#256abf; --s450:#3987e5; --s550:#6da7ec; --s700:#b7d3f6;
  --good:#0ca30c; --crit:#e66767; color-scheme:dark;
}}
:root[data-theme="dark"]{
  --plane:#0b0d10; --surface:#171a1d; --raise:#1e2227;
  --ink:#eef1f4; --ink-2:#b4bcc4; --ink-muted:#858e98;
  --rule:#2b3036; --grid:#262b30; --axis:#3c4349; --quad:rgba(57,135,229,.06);
  --accent:#e0a83c; --accent-2:#6da7ec;
  --s250:#184f95; --s350:#256abf; --s450:#3987e5; --s550:#6da7ec; --s700:#b7d3f6;
  --good:#0ca30c; --crit:#e66767; color-scheme:dark;
}
*{box-sizing:border-box}
body{background:var(--plane);color:var(--ink);font-family:var(--b);font-size:16px;line-height:1.6;-webkit-font-smoothing:antialiased}
.wrap{max-width:1020px;margin:0 auto;padding-inline:20px;padding-block:28px 72px;display:flex;flex-direction:column;gap:30px}
h1,h2,h3,h4,.eyebrow,.tick,.val,.chip,.arch,th,.mname{font-family:var(--d)}
.eyebrow{font-size:11px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:var(--accent);margin:0}

/* masthead */
.mast{border-top:3px solid var(--ink);padding-top:16px}
.mast h1{font-family:var(--d);font-weight:800;font-size:clamp(30px,5.4vw,46px);line-height:1.02;letter-spacing:-.02em;margin:10px 0 8px;text-wrap:balance}
.mast .sub{font-size:18px;color:var(--ink-2);margin:0 0 18px;max-width:62ch}
.meta{display:flex;flex-wrap:wrap;gap:0;border-top:1px solid var(--rule);border-bottom:1px solid var(--rule)}
.meta div{flex:1 1 150px;min-width:0;padding:10px 14px 10px 0;border-right:1px solid var(--rule)}
.meta div:last-child{border-right:0}
.meta dt{font-family:var(--d);font-size:10px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:var(--ink-muted);margin:0 0 2px}
.meta dd{margin:0;font-family:var(--m);font-size:13px;color:var(--ink)}

/* stat strip */
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:1px;background:var(--rule);border:1px solid var(--rule)}
.stat{background:var(--surface);padding:14px 16px}
.stat b{display:block;font-family:var(--d);font-weight:800;font-size:28px;line-height:1.1;letter-spacing:-.02em}
.stat span{display:block;font-family:var(--d);font-size:10.5px;font-weight:600;letter-spacing:.1em;text-transform:uppercase;color:var(--ink-muted);margin-top:4px}
.stat em{display:block;font-style:normal;font-size:13.5px;color:var(--ink-2);margin-top:6px;line-height:1.4}

section{display:flex;flex-direction:column;gap:14px}
h2{font-family:var(--d);font-weight:800;font-size:clamp(21px,3vw,27px);letter-spacing:-.015em;margin:0;text-wrap:balance}
h2 .num{font-family:var(--m);font-size:13px;font-weight:500;color:var(--accent);margin-right:10px;vertical-align:4px}
p{margin:0;max-width:68ch}
p.lead{font-size:17.5px}
.sec-rule{height:1px;background:var(--rule);margin-top:6px}

/* findings */
.find{display:flex;flex-direction:column;gap:16px}
.f{display:grid;grid-template-columns:34px 1fr;gap:14px;align-items:start}
.f .k{font-family:var(--m);font-size:12px;font-weight:600;color:var(--accent);padding-top:5px}
.f h3{font-family:var(--d);font-weight:600;font-size:17px;margin:0 0 3px;letter-spacing:-.01em}
.f p{color:var(--ink-2);font-size:15.5px}

/* chart cards */
.cc{background:var(--surface);border:1px solid var(--rule);padding:18px 18px 14px}
.cc h3{margin:0 0 3px;font-size:16px;font-weight:600}
.cc .cap{font-size:14px;color:var(--ink-2);margin:0 0 12px;max-width:72ch}
.cbody{overflow-x:auto}
.chart{display:block;width:100%;min-width:560px;height:auto}
.tick{font-family:var(--m);font-size:10px;fill:var(--ink-muted)}
.axttl{font-family:var(--d);font-size:10.5px;font-weight:600;letter-spacing:.1em;text-transform:uppercase;fill:var(--ink-muted)}
.rowlab{font-family:var(--d);font-size:12px;font-weight:500;fill:var(--ink)}
.ptlab{font-family:var(--d);font-size:11px;font-weight:500;fill:var(--ink-2)}
.quadlab{font-family:var(--d);font-size:10.5px;font-weight:600;letter-spacing:.07em;text-transform:uppercase;fill:var(--ink-muted)}
.val{font-family:var(--m);font-size:11px;fill:var(--ink-2)}
.hv{cursor:default;transition:opacity .12s}
.chart:hover .hv{opacity:.45}.chart .hv:hover{opacity:1}
.key{display:flex;flex-wrap:wrap;gap:4px 16px;margin-top:10px;padding-top:10px;border-top:1px solid var(--grid)}
.key span{display:inline-flex;align-items:center;gap:6px;font-family:var(--d);font-size:11.5px;color:var(--ink-2)}
.key i{width:11px;height:11px;border-radius:2px;display:inline-block}

/* triage */
.tri{display:grid;gap:12px}
.t{background:var(--surface);border:1px solid var(--rule);border-left:3px solid var(--axis);padding:14px 16px}
.t.t1{border-left-color:var(--crit)}.t.t2{border-left-color:var(--accent)}.t.t3{border-left-color:var(--good)}
.t h3{font-family:var(--d);font-size:15px;font-weight:600;margin:0 0 4px;display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.t h3 .tag{font-family:var(--m);font-size:10px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;padding:2px 6px;border-radius:2px;background:var(--raise);color:var(--ink-2);border:1px solid var(--rule)}
.t p{font-size:15px;color:var(--ink-2)}
.t p + p{margin-top:7px}
.t b{color:var(--ink);font-weight:500;font-family:var(--d);font-size:14.5px}

/* groups */
.grp{background:var(--surface);border:1px solid var(--rule);padding:14px 16px}
.ghead{display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap;margin-bottom:8px}
.gn{font-family:var(--m);font-size:11px;color:var(--ink-muted)}
.gnames{font-family:var(--d);font-size:14px;font-weight:500;margin-bottom:6px}
.gtxt{font-size:15px;color:var(--ink-2)}
.arch{display:inline-block;font-family:var(--d);font-size:10.5px;font-weight:600;letter-spacing:.07em;text-transform:uppercase;padding:3px 8px;border-radius:2px;border:1px solid}
.a1{color:var(--s550);border-color:var(--s450);background:var(--quad)}
.a2{color:var(--accent);border-color:var(--accent);background:transparent}
.a3{color:var(--s450);border-color:var(--s250);background:transparent}
.a4{color:var(--ink-2);border-color:var(--rule);background:var(--raise)}

/* cards */
.roster{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:12px}
.card{background:var(--surface);border:1px solid var(--rule);padding:14px 15px 15px;display:flex;flex-direction:column;gap:11px;min-width:0}
.card h3{font-family:var(--d);font-size:16px;font-weight:600;margin:0;letter-spacing:-.01em}
.cmeta{font-family:var(--m);font-size:11px;color:var(--ink-muted);margin:2px 0 8px}
.metrics{display:flex;flex-direction:column;gap:7px}
.mrow{display:grid;grid-template-columns:1fr auto;gap:2px 8px;align-items:center}
.mname{font-size:11px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:var(--ink-muted);grid-column:1}
.mval{font-family:var(--m);font-size:13px;font-weight:500;text-align:right;font-variant-numeric:tabular-nums}
.zt{position:relative;grid-column:1;height:5px;border-radius:3px;background:var(--grid);margin-top:2px}
.zt::before{content:"";position:absolute;left:50%;top:-2px;bottom:-2px;width:1px;background:var(--axis)}
.zt i{position:absolute;top:-2.5px;width:10px;height:10px;border-radius:50%;background:var(--s450);border:2px solid var(--surface);transform:translateX(-50%)}
.mz{font-family:var(--m);font-size:11px;color:var(--ink-2);text-align:right;font-variant-numeric:tabular-nums}
.chip{grid-column:1/-1;justify-self:start;font-size:10px;font-weight:600;letter-spacing:.07em;text-transform:uppercase;padding:1px 6px;border-radius:2px;border:1px solid;margin-top:1px}
.b-el{color:#fff;background:var(--s700);border-color:var(--s700)}
:root[data-theme="dark"] .b-el,:root:not([data-theme="light"]) .b-el{color:#0b0d10}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .b-el{color:#0b0d10}}
.b-hi{color:var(--s550);background:transparent;border-color:var(--s450)}
.b-co{color:var(--ink-2);background:transparent;border-color:var(--axis)}
.b-de{color:var(--accent);background:transparent;border-color:var(--accent)}
.b-pr{color:var(--crit);background:transparent;border-color:var(--crit)}
.chip-n{color:var(--ink-muted);border-color:var(--grid)}
.focus{font-size:14.5px;color:var(--ink-2);border-top:1px solid var(--grid);padding-top:10px;margin-top:auto}
.focus span{display:block;font-family:var(--d);font-size:10px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:var(--accent);margin-bottom:3px}

/* table */
.tblwrap{overflow-x:auto;border:1px solid var(--rule);background:var(--surface)}
table{border-collapse:collapse;width:100%;min-width:900px;font-family:var(--m);font-size:12px}
th{font-family:var(--d);font-size:10px;font-weight:600;letter-spacing:.07em;text-transform:uppercase;text-align:right;color:var(--ink-muted);padding:9px 8px;border-bottom:1px solid var(--axis);white-space:nowrap;position:sticky;top:0;background:var(--surface)}
th:first-child,td.nm{text-align:left}
td{padding:7px 8px;text-align:right;border-bottom:1px solid var(--grid);font-variant-numeric:tabular-nums;white-space:nowrap}
td.nm{font-family:var(--d);font-size:12.5px;font-weight:500}
tr:last-child td{border-bottom:0}

/* method */
.method{background:var(--surface);border:1px solid var(--rule);padding:16px 18px;display:flex;flex-direction:column;gap:11px}
.method h3{font-family:var(--d);font-size:13px;font-weight:600;letter-spacing:.07em;text-transform:uppercase;margin:0;color:var(--ink-muted)}
.method p{font-size:14.5px;color:var(--ink-2);max-width:74ch}
.method p b{color:var(--ink);font-weight:500}
.bands{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:10px}
.bd{border-top:1px solid var(--rule);padding-top:8px}
.bd h4{font-family:var(--d);font-size:11px;font-weight:600;letter-spacing:.07em;text-transform:uppercase;margin:0 0 5px}
.bd ul{margin:0;padding:0;list-style:none;font-family:var(--m);font-size:11.5px;color:var(--ink-2);display:flex;flex-direction:column;gap:2px}
footer{border-top:1px solid var(--rule);padding-top:14px;font-size:13px;color:var(--ink-muted);display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap}
#tip{position:fixed;z-index:50;pointer-events:none;background:var(--ink);color:var(--plane);font-family:var(--d);font-size:12px;padding:6px 9px;border-radius:3px;max-width:280px;line-height:1.4;opacity:0;transition:opacity .1s}
@media (prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}
@media (max-width:560px){.meta div{flex-basis:50%;border-right:0}.mast h1{font-size:30px}}
</style>

<div class="wrap">

<header class="mast">
  <p class="eyebrow">N1 Performance Lab &middot; Neuromuscular Profile</p>
  <h1>Capital 1 Countermovement Jump Profile</h1>
  <p class="sub">Twenty athletes, one morning, dual force plates. What the plate says about how this squad produces force, who can be loaded, and who needs looking at before she jumps again.</p>
  <dl class="meta">
    <div><dt>Test</dt><dd>CMJ, no arm swing</dd></div>
    <div><dt>System</dt><dd>VALD ForceDecks</dd></div>
    <div><dt>Date</dt><dd>8 Oct 2026</dd></div>
    <div><dt>Window</dt><dd>7:25&ndash;8:20 AM PHT</dd></div>
    <div><dt>Athletes</dt><dd>20 analysed</dd></div>
    <div><dt>Load</dt><dd>Body mass only</dd></div>
  </dl>
</header>

<div class="stats">
  <div class="stat"><b>31.7</b><span>Mean jump height, cm</span><em>SD 5.4 cm. The spread, not the mean, is the story.</em></div>
  <div class="stat"><b>16.2</b><span>Top-3 to bottom-3 gap, cm</span><em>39.6 cm at the top, 19.9 cm at the bottom. Two different training problems.</em></div>
  <div class="stat"><b>+0.94</b><span>r, power per kg to height</span><em>Relative power explains almost all of the jump height in this squad.</em></div>
  <div class="stat"><b>&minus;0.52</b><span>r, body mass to height</span><em>The heavier athletes are not producing force in proportion to their mass.</em></div>
</div>

<section>
  <h2><span class="num">01</span>What the data says</h2>
  <div class="sec-rule"></div>
  <div class="find">
    <div class="f"><span class="k">01</span><div>
      <h3>This is a strength problem, not a jumping problem</h3>
      <p>Peak power per kilogram predicts jump height almost perfectly here (r = +0.94, residual SD 1.8 cm). Body mass works against it (r = &minus;0.52). Crucially, absolute early force is flat across body mass (r = &minus;0.01): the heavier athletes produce no more force in the first 100 ms than the lightest ones do. Six athletes carry 72&ndash;76 kg on a force output built for 60. More jump volume will not fix that. Force will.</p></div></div>
    <div class="f"><span class="k">02</span><div>
      <h3>The squad splits cleanly at 66 kg</h3>
      <p>Ten athletes under 66 kg average 35.0 cm at 52.0 W/kg. Six at 70 kg or more average 29.7 cm at 45.3 W/kg, and they generate the highest absolute power (3394 W) and the highest takeoff momentum (181 N&middot;s). That mass is an asset at the net and a tax on jump height. Which one it is depends on position, and position data is not in this export. Join it before the next test.</p></div></div>
    <div class="f"><span class="k">03</span><div>
      <h3>Early force is a strategy marker, not a performance marker</h3>
      <p>The share of takeoff impulse delivered in the first 100 ms ranges from 30% to 60% across the squad and has no relationship to jump height at all (r = +0.05). Treat it as the profile of how an athlete builds force, not as a scoreboard. Read in that light it separates the squad into four workable groups, in section 03.</p></div></div>
    <div class="f"><span class="k">04</span><div>
      <h3>Two athletes break the model</h3>
      <p>Janel Maraguinot jumps 5.1 cm below what her relative power predicts (&minus;2.9 SD) while producing normal early force. Rachel Jorvina is 3.1 cm under (&minus;1.7 SD) and her early impulse halved between two trials. Everyone else lands within 2.7 cm of prediction. Those two are mechanical or clinical cases, not conditioning cases.</p></div></div>
  </div>
</section>

<section>
  <h2><span class="num">02</span>Jump height, ranked</h2>
  <div class="sec-rule"></div>
  <p class="lead">Impulse&ndash;momentum jump height, best trial. Shading tracks magnitude, from the darkest band at the top to the lightest at the bottom. Three athletes clear 38 cm; four sit below 28 cm.</p>
  <div class="cc">
    <h3>Jump height (impulse&ndash;momentum)</h3>
    <p class="cap">Dashed line marks the squad mean of 31.7 cm. Hover any bar for the z-score and band.</p>
    <div class="cbody">__CH1__</div>
    <div class="key">
      <span><i style="background:var(--s700)"></i>Elite &ge;38</span><span><i style="background:var(--s550)"></i>High 33&ndash;37.9</span>
      <span><i style="background:var(--s450)"></i>Competitive 28&ndash;32.9</span><span><i style="background:var(--s350)"></i>Developing 23&ndash;27.9</span>
      <span><i style="background:var(--s250)"></i>Priority &lt;23</span>
    </div>
  </div>
</section>

<section>
  <h2><span class="num">03</span>Four training groups</h2>
  <div class="sec-rule"></div>
  <p class="lead">Output ceiling on one axis, early force on the other, each split at the squad mean. Where an athlete sits decides what she trains next. Position in the quadrant carries the group; the labels name it.</p>
  <div class="cc">
    <h3>Output ceiling against rate of force development</h3>
    <p class="cap">Peak power per kilogram (horizontal) against concentric impulse in the first 100 ms per kilogram (vertical). Dashed lines are the squad means, 48.5 W/kg and 1.13 N&middot;s/kg.</p>
    <div class="cbody">__CH2__</div>
  </div>
  <div class="tri">__GROUPS__</div>
</section>

<section>
  <h2><span class="num">04</span>Who converts force into height</h2>
  <div class="sec-rule"></div>
  <p class="lead">Jump height predicted from relative power (height = &minus;14.2 + 0.948 &times; W/kg), then measured against what each athlete actually produced. A bar near zero means the jump matches the engine. A long negative bar means force is being made and lost.</p>
  <div class="cc">
    <h3>Height above or below prediction</h3>
    <p class="cap">Residual in centimetres. Residual SD is 1.8 cm, so anything beyond &plusmn;3.5 cm is outside normal measurement spread. Red marks the two cases that are.</p>
    <div class="cbody">__CH3__</div>
    <div class="key">
      <span><i style="background:var(--s450)"></i>Within normal spread</span>
      <span><i style="background:var(--crit)"></i>Beyond &minus;2 cm: investigate</span><span>Bars left of the axis fall short of prediction, right of it exceed it.</span>
    </div>
  </div>
</section>

<section>
  <h2><span class="num">05</span>Action list</h2>
  <div class="sec-rule"></div>
  <div class="tri">
    <div class="t t1">
      <h3>Screen before loading <span class="tag">this week</span></h3>
      <p><b>Janel Maraguinot.</b> 19.9 cm, lowest in the squad, from 41.4 W/kg and normal early force (1.08 N&middot;s/kg, 55% of her takeoff impulse delivered in the first 100 ms). She builds force on schedule and then loses it. Lowest takeoff velocity in the squad at 1.98 m/s. Screen knee and ankle range, patellar tendon load tolerance, and watch a slow-motion countermovement before any jump prescription.</p>
      <p><b>Rachel Jorvina.</b> Two trials, 45 minutes apart. Early impulse 55.4 N&middot;s then 26.5 N&middot;s on a two-rep set that was dropped from this analysis. Height 3.1 cm under prediction. Her braking is not repeatable. Re-test with video before programming.</p>
    </div>
    <div class="t t2">
      <h3>Strength base, hold jump volume <span class="tag">block 1</span></h3>
      <p><b>Cherry Rose Nunag, Princes Madrigal, Ysabel Jimenez, Sydney Niegos, Jasmine Nabor.</b> All below 45 W/kg, four of them above 68 kg. Nunag is the clearest case: 0.65 N&middot;s/kg early impulse and 29.8% of takeoff impulse in the first 100 ms, both squad lows. Heavy bilateral strength, braking and isometric work. Rate work comes after, not alongside.</p>
      <p><b>Kecelyn Galdones and May Ann Nuique</b> belong here too for a different reason. Their early force is excellent (1.47 and 1.37 N&middot;s/kg) and their output ceiling is the brake. Galdones produces the highest absolute early impulse in the squad at 110.1 N&middot;s. Neither will move on more jumping.</p>
    </div>
    <div class="t t3">
      <h3>Rate work, protect the ceiling <span class="tag">ongoing</span></h3>
      <p><b>Erika Santos, Pauline Gaston, Vanessa Gandler.</b> Power is there, the first 100 ms is slow. Gandler is the sharpest case at 0.94 N&middot;s/kg and 37% of her impulse in the early window, which will show up as late block transitions before it shows up in a jump test. Short-contact plyometrics, drop jumps, stiffness work.</p>
      <p><b>Julia Coronel, Khy Cepada, Bernadett Pepito, Roma Doromal, France Ronquillo, Athena Abbu, Bella Belen.</b> Complete profiles. Maintain the plyometric work and raise the absolute force pool. Pepito is the one to watch: the best jump per kilogram in the squad but the second-lowest absolute power, which is a disadvantage at the net rather than on a force plate.</p>
    </div>
  </div>
</section>

<section>
  <h2><span class="num">06</span>Individual profiles</h2>
  <div class="sec-rule"></div>
  <p class="lead">One card per athlete, ranked by jump height. The marker on each track shows where she sits against the squad, centre line being squad mean, full width being &plusmn;3 standard deviations. Bands are N1 Lab reference ranges for women's indoor volleyball, listed in the method note.</p>
  <div class="roster">__CARDS__</div>
</section>

<section>
  <h2><span class="num">07</span>Full data</h2>
  <div class="sec-rule"></div>
  <p class="lead">Every value behind the charts. Takeoff velocity and momentum are derived from impulse&ndash;momentum jump height; the residual is centimetres above or below the height predicted by relative power.</p>
  <div class="tblwrap">
    <table>
      <thead><tr><th>Athlete</th><th>Mass kg</th><th>Height cm</th><th>z</th><th>Peak W</th><th>W/kg</th><th>z</th>
      <th>Imp&#8209;100 N&middot;s</th><th>N&middot;s/kg</th><th>z</th><th>% of takeoff</th><th>v m/s</th><th>Momentum N&middot;s</th><th>Resid cm</th></tr></thead>
      <tbody>__TROWS__</tbody>
    </table>
  </div>
</section>

<section>
  <h2><span class="num">08</span>Method and caveats</h2>
  <div class="sec-rule"></div>
  <div class="method">
    <h3>Data handling</h3>
    <p>Source is a single ForceDecks CMJ export, 21 test records across 20 athletes, body mass only, no additional load. <b>Rachel Jorvina was tested twice</b> (8:05 AM, 3 reps; 8:08 AM, 2 reps). The second record returned a concentric impulse at 100 ms of 26.5 N&middot;s, more than three standard deviations below the squad mean of 74.8 N&middot;s, with no matching drop in peak power. That is a technique fault or a mistimed rep, not a performance change, so the 8:05 record is used throughout and the 8:08 record is excluded. Her two trials are still the reason she appears on the screening list.</p>
    <p><b>Checked and clean:</b> testing ran across 55 minutes and the correlation between test time and jump height is &minus;0.16, which is noise at this sample size. The 2.8 cm difference between the early and late groups is explained by body mass (68.9 kg late against 65.3 kg early), not by warm-up decay. <b>One protocol note:</b> rep counts were not uniform. Galdones, Cepada and Gaston performed four reps, everyone else three. Best-trial selection therefore drew from a slightly larger pool for those three. Standardise to three reps next round.</p>
    <p><b>Derived values.</b> Takeoff velocity is &radic;(2gh) from impulse&ndash;momentum jump height, with g = 9.81 m/s&sup2;. Momentum is body mass &times; takeoff velocity, which equals net concentric impulse and is the quantity that matters for block timing. The impulse share column expresses the first 100 ms as a percentage of that total. Z-scores and percentiles are within-squad (n = 20), so a positive z means above this group, not above a population.</p>
    <h3>Reference bands</h3>
    <div class="bands">
      <div class="bd"><h4>Jump height, cm</h4><ul><li>Elite &ge; 38.0</li><li>High 33.0&ndash;37.9</li><li>Competitive 28.0&ndash;32.9</li><li>Developing 23.0&ndash;27.9</li><li>Priority &lt; 23.0</li></ul></div>
      <div class="bd"><h4>Peak power, W/kg</h4><ul><li>Elite &ge; 55.0</li><li>High 50.0&ndash;54.9</li><li>Competitive 45.0&ndash;49.9</li><li>Developing 40.0&ndash;44.9</li><li>Priority &lt; 40.0</li></ul></div>
      <div class="bd"><h4>Impulse @100 ms, N&middot;s/kg</h4><ul><li>Elite &ge; 1.40</li><li>High 1.20&ndash;1.39</li><li>Competitive 1.00&ndash;1.19</li><li>Developing 0.85&ndash;0.99</li><li>Priority &lt; 0.85</li></ul></div>
    </div>
    <p>These are N1 Lab internal bands for women's indoor volleyball on dual force plates using the impulse&ndash;momentum method. They are reference ranges for interpretation, not published population norms, and they are not interchangeable with flight-time or jump-mat figures, which read several centimetres higher. Hold the bands fixed across test rounds so change is readable.</p>
    <h3>What this test does not tell you</h3>
    <p>A bilateral CMJ with no arm swing says nothing about asymmetry, approach jump height, reactive strength, or landing mechanics. Add a single-leg CMJ or a drop jump for the first two, and spike-approach video for the third. Positions are absent from this export; join them in before the next round, because the mass finding in section 01 reads differently for a middle blocker than for a setter.</p>
  </div>
</section>

<footer>
  <span>N1 Performance Lab &middot; Capital 1 &middot; CMJ round 1, 8 Oct 2026</span>
  <span>Prepared 10 Oct 2026</span>
</footer>
</div>

<div id="tip" role="status" aria-live="off"></div>
<script>
(function(){
  var tip=document.getElementById('tip');
  function show(e,t){tip.innerHTML=t;tip.style.opacity='1';move(e);}
  function move(e){
    var r=tip.getBoundingClientRect();
    var x=e.clientX+14, y=e.clientY+14;
    if(x+r.width>window.innerWidth-8)x=e.clientX-r.width-14;
    if(y+r.height>window.innerHeight-8)y=e.clientY-r.height-14;
    tip.style.left=Math.max(8,x)+'px';tip.style.top=Math.max(8,y)+'px';
  }
  function hide(){tip.style.opacity='0';}
  document.querySelectorAll('.hv').forEach(function(el){
    var t=el.getAttribute('data-tip');
    el.addEventListener('mouseenter',function(e){show(e,t);});
    el.addEventListener('mousemove',move);
    el.addEventListener('mouseleave',hide);
  });
  document.addEventListener('scroll',hide,{passive:true});
})();
</script>
'''
for k in ['CH1','CH2','CH3','CARDS','TROWS','GROUPS']:
    HTML=HTML.replace('__%s__'%k,P[k])
open(os.path.join(ROOT,'reports','capital1-cmj-2026-10-08.html'),'w').write(HTML)
print(len(HTML))
