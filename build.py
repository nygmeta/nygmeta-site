"""Builds the static nygmeta.com site from the content below. Run: python3 build.py"""
import os, html, glob

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "docs")
os.makedirs(OUT, exist_ok=True)

NAV = [("index.html", "Home"), ("lab-automation.html", "Lab Automation"),
       ("openlabai.html", "OpenLabAI"), ("humanoids.html", "Humanoids"), ("retina-chip.html", "Retina Chip"), ("nur-lighting.html", "Nur Lighting"),
       ("robotics.html", "Robotics"), ("spiderharp.html", "SpiderHarp"),
       ("art.html", "Art"), ("about.html", "About")]

CSS = """
:root{--bg:#dcefff;--fg:#14213a;--muted:#48566b;--accent:#b4532a;--card:#fff;--line:#c4d9ee;--sky:linear-gradient(180deg,#9fd3ff 0%,#cfe9ff 34%,#eef7ff 68%,#fff1df 100%)}
@media (prefers-color-scheme:dark){:root:not([data-theme=light]){--bg:#10203f;--fg:#eef3fb;--muted:#b3c0d6;--accent:#f0a070;--card:#182b50;--line:#2c4069;--sky:linear-gradient(180deg,#0a1a3a 0%,#16305e 45%,#2b3f77 78%,#5a4a7a 100%)}}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);background-image:var(--sky);background-attachment:fixed;min-height:100vh;color:var(--fg);font:17px/1.65 Inter,system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
a{color:var(--accent)}img{max-width:100%;height:auto;display:block;border-radius:10px}
header{position:sticky;top:0;z-index:5;background:color-mix(in srgb,var(--bg) 78%,transparent);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
.bar{max-width:1080px;margin:0 auto;padding:12px 16px;display:flex;align-items:center;gap:16px;flex-wrap:wrap}
.brand{font-weight:700;letter-spacing:.02em;text-decoration:none;color:var(--fg);margin-right:auto}
nav{display:flex;flex-wrap:wrap;gap:4px 16px}nav a{color:var(--muted);text-decoration:none;font-size:15px;white-space:nowrap}nav a.on,nav a:hover{color:var(--fg)}
main{max-width:860px;margin:0 auto;padding:40px 16px 80px}
h1{font-size:clamp(30px,5vw,44px);line-height:1.15;margin:0 0 12px}h2{font-size:26px;margin:48px 0 12px}h3{font-size:20px;margin:32px 0 8px}
.lede{font-size:20px;color:var(--muted);margin:0 0 28px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:14px;margin:24px 0}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:18px;margin:28px 0}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;overflow:hidden;text-decoration:none;color:var(--fg);transition:transform .15s}
.card:hover{transform:translateY(-3px)}.card img{border-radius:0;aspect-ratio:4/3;object-fit:cover;width:100%}
.card div{padding:12px 14px}.card b{display:block}.card span{color:var(--muted);font-size:14px}
.hero{display:grid;grid-template-columns:220px 1fr;gap:28px;align-items:center;margin-bottom:24px}.hero img{aspect-ratio:1;object-fit:cover;border-radius:50%}@media (max-width:640px){.hero{grid-template-columns:1fr}.hero img{width:160px}}
.cols{columns:3 200px;font-size:15px;color:var(--muted)}.cols li{break-inside:avoid}
blockquote{border-left:3px solid var(--accent);margin:32px 0;padding:4px 18px;font-size:20px}
.video{position:relative;padding-top:56.25%;margin:24px 0}.video iframe{position:absolute;inset:0;width:100%;height:100%;border:0;border-radius:10px}
.steps{list-style:none;counter-reset:s;padding:0;margin:24px 0}
.steps li{counter-increment:s;position:relative;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px 16px 14px 58px;margin:0 0 10px}
.steps li::before{content:counter(s);position:absolute;left:16px;top:14px;width:28px;height:28px;border-radius:50%;background:var(--accent);color:var(--bg);font-weight:700;font-size:15px;display:grid;place-items:center}
.steps b{display:block}.steps span{color:var(--muted);font-size:16px}
.flow{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:24px 0;font-size:15px}
.flow div{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:8px 12px}
.flow div.gate{border-color:var(--accent);color:var(--accent);font-weight:600}.flow i{color:var(--muted);font-style:normal}
.tablewrap{overflow-x:auto;margin:20px 0}table{border-collapse:collapse;width:100%;font-size:16px}
th,td{text-align:left;vertical-align:top;padding:10px 12px;border-bottom:1px solid var(--line)}th{color:var(--muted);font-weight:600;font-size:14px}
code{background:var(--card);border:1px solid var(--line);border-radius:5px;padding:1px 5px;font-size:.88em}
.sq{font-family:ui-monospace,"SF Mono",SFMono-Regular,Menlo,Consolas,monospace;font-size:16px;line-height:1.75}
.sq h1{text-transform:uppercase;text-align:center;font-family:Inter,system-ui,-apple-system,"Helvetica Neue",Arial,sans-serif;font-weight:800;letter-spacing:.03em;font-size:clamp(28px,5.2vw,50px);margin:24px 0 36px}
.sq h2{font-size:18px;font-weight:700;margin:40px 0 14px}
.sq p{margin:0 0 20px}.sq img{border-radius:0;margin:0 0 28px;width:100%}
.sq .big{font-size:clamp(18px,2.6vw,24px);line-height:1.5;margin:36px 0 20px}
.sq .cap{font-size:14px;color:var(--muted);margin:0 0 10px}
.sq .split{display:grid;grid-template-columns:2.4fr 1fr;gap:16px;align-items:start;margin:0 0 28px}.sq .split img{margin:0 0 16px}
.sq .pair{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin:0 0 28px}.sq .pair img{margin:0}
.sq .side{display:grid;grid-template-columns:1fr 200px;gap:20px;align-items:center;margin:0 0 28px}.sq .side img{margin:0}
.sq .cols{font-family:Inter,system-ui,sans-serif}
@media (max-width:640px){.sq .split,.sq .pair,.sq .side{grid-template-columns:1fr}.sq .side img{max-width:200px}}
.sq .grid{display:grid;grid-template-columns:repeat(5,1fr);gap:10px;margin:0 0 28px}.sq .grid a{display:block}.sq .grid img{margin:0;width:100%;aspect-ratio:1;object-fit:cover}.sq .grid.vids{grid-template-columns:repeat(4,1fr)}.sq .grid video{display:block;width:100%;aspect-ratio:9/16;object-fit:cover;background:#000}
@media (max-width:640px){.sq .grid{grid-template-columns:repeat(3,1fr)}.sq .grid.vids{grid-template-columns:repeat(2,1fr)}}
.sq .tl{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin:0 0 28px}.sq .tl a{display:block}.sq .tl img{margin:0;width:100%;aspect-ratio:4/3;object-fit:contain;background:#fff;border-radius:8px;padding:6px}.sq .tl.certs{grid-template-columns:repeat(2,1fr)}
@media (max-width:640px){.sq .tl{grid-template-columns:repeat(2,1fr)}.sq .tl.certs{grid-template-columns:1fr}}
.clips{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:24px 0;align-items:start}.clips video{width:100%;height:auto;background:#000;border-radius:10px}
@media (max-width:640px){.clips{grid-template-columns:1fr 1fr}}
footer{border-top:1px solid var(--line);color:var(--muted);font-size:14px;text-align:center;padding:24px 16px}
@media (max-width:640px){.bar{gap:6px}nav{gap:2px 14px}}
"""

def page(fname, title, body, cls=""):
    nav = "".join(f'<a href="{h}"{" class=on" if h == fname else ""}>{t}</a>' for h, t in NAV)
    doc = f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)} | Ainur Nygmet</title>
<meta name="description" content="Ainur Nygmet: mechanical engineer and robotics founder building intelligent physical systems.">
<link rel="stylesheet" href="style.css?v=5"></head><body>
<header><div class="bar"><a class="brand" href="index.html">AINUR NYGMET</a><nav>{nav}</nav></div></header>
<main class="{cls}">{body}</main>
<footer>© Ainur Nygmet · <a href="https://www.linkedin.com/in/nygmetainur">LinkedIn</a> · <a href="https://github.com/nygmeta/OpenLabAI">OpenLabAI on GitHub</a></footer>
</body></html>"""
    with open(os.path.join(OUT, fname), "w") as f:
        f.write(doc)

def imgs(prefix):
    files = sorted(glob.glob(os.path.join(OUT, "images", prefix + "-*")),
                   key=lambda p: int(p.rsplit("-", 1)[1].split(".")[0]))
    return [os.path.relpath(p, OUT) for p in files]

def gallery(paths):
    return '<div class="grid">' + "".join(f'<a href="{p}"><img src="{p}" loading="lazy" alt=""></a>' for p in paths) + "</div>"

def ps(*paras):
    return "".join(f"<p>{p}</p>" for p in paras)

# ---------- Home ----------
home = imgs("home")
cards = [("lab-automation.html", home[1], "Lab Automation", "Hamilton methods, qualification and workcells"),
         ("openlabai.html", "images/lab-g03.jpg", "OpenLabAI", "AI agents with guardrails for lab robots"),
         ("retina-chip.html", "images/retina-chip.png", "Retina Chip", "Recording living retina tissue on a chip"),
         ("humanoids.html", home[2], "Humanoids for the Lab", "Teleoperated humanoids for lab tasks"),
         ("nur-lighting.html", home[3], "Nur Lighting", "Semi-finalist, Women Entrepreneurship competition"),
         ("nur-lighting.html#ozone", imgs("nur")[-1], "Balancing Ozone", "2nd place in physics, Paris, at 14"),
         ("spiderharp.html", home[5], "SpiderHarp", "Turning mechanical vibrations into music"),
         ("robotics.html", home[4], "Mechanical Engineering Projects", "Aero design, robots, capstone"),
         ("art.html", home[6], "Art", "Painting, poetry and drawing")]
page("index.html", "Portfolio", f"""
<div class="hero"><img src="{home[0]}" alt="Ainur Nygmet"><div><h1>Engineering Physical Intelligence</h1>
<p class="lede">I am a mechanical engineer and robotics founder focused on building intelligent physical systems.</p></div></div>
{ps("I work across laboratory automation, AI agents for lab robots, and humanoid robotics. I have automated workflows used by scientists at Genentech, Guardant Health, Personalis, Hexagon Bio and DINYA DNA, built open-source software that lets AI agents run lab robots under human approval, and led development of humanoid teleoperation systems for laboratory environments.",
    "My interests lie at the intersection of robotics, AI, automation, and manufacturing: building machines that extend human capability and accelerate scientific and industrial progress.")}
<h2>Projects</h2>
<div class="cards">{"".join(f'<a class="card" href="{h}"><img src="{i}" alt="" loading="lazy"><div><b>{t}</b><span>{s}</span></div></a>' for h, i, t, s in cards)}</div>
""")

# ---------- Lab automation (Hexagon) ----------
lab = imgs("lab")
methods = {
 "Cell Culture": ["Dilution Plating", "Electroporation Transformation", "Plasmid Prep", "Plating"],
 "Chemical Genetics": ["Aliquotting", "Colony Hitpicking", "Glycerol Stock and Pooling", "Growth Plate Hitpicking", "Inoculation from Omnitrays", "PCR Setup", "Pooling", "qPCR Dilution and Setup"],
 "Chemistry": ["LCMS Multiplex Hitpicking"],
 "Drug Discovery": ["NPL Dilution", "NPL Hitpicking", "NPL Onboarding"],
 "Forward Genetics": ["6 Cell Dispense", "24 Well Cell Dispense", "24 Well Compound Dispense"],
 "Whole Genome Sequencing": ["gDNA Normalization", "Library Amplification Hitpicking", "Library Normalization", "Library Pooling", "qPCR Dilution"],
 "Fungen": ["gDNA Extraction", "Index Primer", "Index Primer Stamp"],
 "Frag Prep": ["Amplicon Normalization", "Bead Purification", "Lightbench Size Selection", "PCR Setup (plates)", "FragAmp", "Channel-based Bead Purification", "Lightbench Analytics"],
 "Next-Generation Sequencing": ["DNA Addition", "Double Sided Bead Clean", "High Volume Bead Purification", "Normalization", "Pooling (384)", "Pooling"],
 "PlasMod": ["Deletion Hitpicking", "Ligation", "Plasmid Pick and Norm"],
 "PlasMORE": ["Dilution 1:100 Preparation", "Dilution Plating", "Fragment Batch Normalization", "Hitpicking (384)", "Hitpicking", "PCR to VB Dilution Hitpicking", "Plate CherryPick", "Plate Dilution", "Plate Resuspension", "Resuspension"],
 "Quantification": ["Lunatic Stamp"],
 "Reagent Prep": ["PCR Bead Dispense", "Yeast Plasmid Extraction"],
 "Standard Parts": ["Normalization and Aliquot", "Post PCR Pooling", "Secondary Pooling"],
 "Synthetic DNA": ["Consolidation Normalization", "Dilution", "Resuspension"],
 "Tools": ["Glycerol Stock Prep", "IDT VB Plate Processing", "IDT VB Plate Stamping", "Lightbench Quantification", "Pico Hitpicking", "Plate to Tube Hitpick Transfer", "Reagent Dispense", "Tip Consolidation", "Volume QC", "Volume Verification"],
 "Yeast": ["Amplicon Hitpicking", "Backbone Digestion", "Backbone Heat Shock", "Backbone Normalization and Aliquot", "Bead Extraction", "Transformation"],
}
mlist = "".join(f"<li><b>{html.escape(k)}</b>: {html.escape(', '.join(v))}</li>" for k, v in methods.items())
def L(n, alt=""):
    return f'<img src="{lab[n - 1]}" alt="{html.escape(alt)}" loading="lazy">'

page("lab-automation.html", "Lab Automation", f"""
<h1>Lab Automation</h1>
<p>I am a lab automation engineer who works on both sides of a liquid handler: I write and optimize the methods, and I service, calibrate and repair the hardware they run on. I have done this in drug discovery (Hexagon Bio), clinical genomics (Personalis, Guardant Health), DNA synthesis (DINYA DNA) and biologics manufacturing (Genentech). My goal in each lab is the same: automated runs that scientists can trust and data that can be traced back to a verified instrument.</p>
<h2>1. Liquid handler method development and optimization</h2>
<ul><li><b>50+ Hamilton Venus methods at Hexagon Bio</b>, run more than 300 times a month across 10 STARs: cell plating, dilution plating, transformation, PCR and qPCR setup, bead purification, normalization, pooling, hitpicking and sample preparation for LC-MS</li><li><b>9 Venus methods for a DNA synthesis cycle at DINYA DNA</b>, using the 1-channel, 8-channel and 384 heads, driven by worklists and verified on the hardware</li><li><b>Liquid class development</b>: built new liquid classes for 1 to 2 µL transfers that fixed under-dispensing, and verified liquid classes by weight with the Hamilton verification kit</li><li><b>Bench protocol to automated method</b>: I interview and observe the scientists, write the method, teach the deck, test with water and then real samples, and release it with a deck image and a written procedure</li><li><b>Finding and reducing variability</b>: found a bottle filler over-dispensing by 3.5 percent and corrected it with gravimetric measurement across more than 1,000 bottles; wrote custom labware definitions for non-standard plates, tubes and bottles</li></ul>
<h2>2. Workcell bring-up, scale-up and daily support</h2>
<ul><li><b>Bring-up from scratch</b>: set up a Hamilton STARlet for a new chemistry at DINYA DNA, including deck layout, position teaching, iSWAP setup and plate definitions</li><li><b>Qualification of new instruments</b>: performance qualification of a new STAR for a companion diagnostics project at Personalis, with the written report; installation and operational qualification of STARs and STARlets at Guardant Health; commissioning, site acceptance, IQ and OQ of a semi-automated inspection line under cGMP at Genentech</li><li><b>Scheduled workcell</b>: integrated gDNA extraction into a workcell run by HighRes Cellario at Hexagon Bio, scripting in C#. The workcell had two STARlets, two centrifuges, a plate sealer and peeler, a plate reader, a capper and decapper, and twenty incubator shakers. I hold the Cellario certification</li><li><b>Scale</b>: methods I wrote accounted for about 250 of the lab's runs in a 30-day period</li><li><b>Daily support and handoff</b>: trained more than 40 scientists on 130+ methods, wrote the SOPs, and designed a deck image for every method so the scientist sees exactly what to load and where</li></ul>
<h2>3. Troubleshooting and reliability</h2>
<ul><li><b>Fleet service</b>: maintained 78 Hamilton STARs and STARlets in a CLIA clinical lab at Guardant Health, with on-call response and root cause analysis when a robot failed</li><li><b>Failure modes I have diagnosed</b>: mis-taught plate, gripper and iSWAP positions, step loss, worn stop disks and o-rings, damaged channels, failed shakers, and operator loading errors</li><li><b>Root cause, then prevention</b>: at DINYA DNA I traced a tip crash to the reach limit of the 384 head, changed the deck, and added abort-on-error handling so a failed step stops the run safely</li><li><b>Error handling in the method</b>: recovery options set per step in Venus, so a low-volume or missing-tip error repeats, excludes the channel or pauses for the user, as the assay requires</li><li><b>Tracking</b>: built SQL pipelines over lab process data at Hexagon Bio to track deviations, outcomes and run counts per instrument</li><li><b>Vendors</b>: worked with Hamilton and Formulatrix service on repairs and escalations</li></ul>
<h2>4. Calibration and quality control</h2>
<ul><li><b>Preventive maintenance on STARs and STARlets</b>: replaced stop disks, o-rings and washers, re-taught deck positions, and ran water runs to confirm every aspiration, dispense, plate move and barcode read</li><li><b>Verification reports</b>: position verification and volume verification for the 8 channels and the 96 head, plus temperature, shaker and barcode verification, with the instrument configuration recorded before and after</li><li><b>Gravimetric and photometric checks</b>: Hamilton field verification kit by weight, and Artel photometric volume verification during operational qualification</li><li><b>Dye-based accuracy and precision</b>: validated a Formulatrix Tempest dispenser across 12 chips by absorbance, and reported percent error and CV by chip and nozzle</li><li><b>Other equipment</b>: routine maintenance on QIAsymphony extraction systems, centrifuges and plate sealers; HEPA filter replacement on Hamilton enclosures used with BSL-2 microbes</li><li><b>Records</b>: maintenance and qualification reports, SOPs and training materials in regulated settings (CLIA, companion diagnostics, cGMP)</li></ul>
<h2>5. Software and data</h2>
<ul><li><b>Python</b>: built and open-sourced control software for lab robots (<a href="openlabai.html">OpenLabAI</a>), with a simulated robot, automated test suites that run on every change, and a structured record of each run: operator, protocol, step timestamps and errors</li><li><b>SQL and C#</b>: process data pipelines and workcell integration scripts</li><li><b>Control and scheduling software</b>: Hamilton Venus (Level 1 and Level 2 certified), HighRes Cellario, Formulatrix Mantis and Tempest, Labcyte Echo, PyLabRobot</li></ul>
<h2>Hamilton Expertise, Hardware and Software</h2>
<p>I know Hamilton liquid handlers in depth, from both sides. I was an in-house service engineer at Guardant Health, so I can install, qualify, maintain and repair STAR and STARlet systems and find the root cause when one fails. I am also a method programmer, so I can take a scientist's manual protocol and turn it into a tested, reliable method in Venus. Because I understand the mechanics as well as the code, I can tell quickly whether a failed run is a hardware fault, a labware definition, a liquid class or a programming error, and fix it myself.</p>
<ul class="cols"><li><b>Liquid class development</b>: building and tuning liquid classes for aqueous, viscous and volatile liquids, and verifying accuracy and precision by gravimetric and absorbance measurement</li><li><b>Liquid types</b>: viscous and non-viscous reagents, low-volume transfers of 1 to 2 µL, magnetic beads, and suspensions of live cells such as yeast and microbial cultures</li><li><b>Tips</b>: the full range of CO-RE tips, including 1000 µL high-volume tips, 300 µL and 50 µL low-volume tips, filtered and non-filtered tips, and hanging-tip racks</li><li><b>Pipetting heads</b>: independent 1000 µL channels, the 96-channel head and the 384-channel head</li><li><b>Plates and labware</b>: 96-well and 384-well plates, PCR plates, deep-well plates, reservoirs, tubes and bottles, each with its own labware definition</li><li><b>Racks and carriers</b>: plate, tip, tube and reagent carriers, plus custom racks and adapters for non-standard containers</li><li><b>Custom components</b>: custom labware definitions, deck layouts, position teaching, iSWAP and CO-RE gripper plate handling</li><li><b>Programming</b>: Venus methods driven by worklists, with error handling and recovery, user prompts and deck images for the scientists who run them</li><li><b>Service</b>: installation and operational qualification, preventive maintenance, HEPA filter replacement, troubleshooting and repair</li></ul>
<h1>My Path in Lab Automation</h1>
<p>Each role added a layer: first commissioning and qualifying automated equipment under cGMP, then servicing a large fleet of liquid handlers, then writing and qualifying methods, then owning methods and a workcell for a whole drug discovery lab, and now bringing up a robot from scratch for a new chemistry.</p>
<h2>1. Genentech · Process Engineer</h2>
<p>My first role after my mechanical engineering degree. I worked with the MSAT (Manufacturing, Science and Technology) inspection team on automated and semi-automated inspection machines for cancer medicines, troubleshooting and testing them in a cGMP environment.</p>
<ul><li>Executed commissioning, site acceptance testing (SAT), installation qualification (IQ) and operational qualification (OQ) of a new semi-automated inspection line</li><li>Learned how regulated equipment is proven: written protocols, test evidence and documented deviations</li><li>Fun fact: 2nd place in the Genentech art competition</li></ul>
<div class="tl"><a href="images/career-gne-line.jpg"><img src="images/career-gne-line.jpg" alt="Automated inspection line with conveyors" loading="lazy"></a><a href="images/career-gne-di100.jpg"><img src="images/career-gne-di100.jpg" alt="Semi-automatic visual inspection machine for vials, ampoules and syringes" loading="lazy"></a><a href="images/career-gne-art.jpg"><img src="images/career-gne-art.jpg" alt="My paintings at the Genentech art competition" loading="lazy"></a></div>

<h2>2. Guardant Health · Automation Service Engineer</h2>
<p>In-house service engineer for a fleet of 78 Hamilton STAR and STARlet liquid handlers in a CLIA clinical lab, plus the instruments around them.</p>
<ul><li><b>Preventive maintenance and on-call response</b>: troubleshooting robots during runs, verifying equipment PM status, replacing seal and peel tape on plate sealers and peelers</li><li><b>QIAsymphony</b> extraction systems: file movement, water runs, restarts, o-ring changes</li><li><b>Other equipment</b>: centrifuges, plate sealers, vortexers, cold storage</li><li><b>Installation qualification (IQ)</b> of STARs and STARlets: instrument information, physical parameters, utility and environmental conditions, parts and components verification, and setup of the arm mount, PC, software, firmware and network, then deck layout teaching</li><li><b>Operational qualification (OQ)</b>: photometric volume verification with Artel MVS, plus preventive maintenance</li></ul>
<div class="tl"><a href="images/career-gh-xpeel.jpg"><img src="images/career-gh-xpeel.jpg" alt="Automated plate seal remover" loading="lazy"></a><a href="images/career-gh-sealer.jpg"><img src="images/career-gh-sealer.jpg" alt="Automated plate sealer" loading="lazy"></a><a href="images/career-gh-instr.jpg"><img src="images/career-gh-instr.jpg" alt="Benchtop lab instrument" loading="lazy"></a><a href="images/career-gh-fridge.jpg"><img src="images/career-gh-fridge.jpg" alt="Laboratory refrigerator" loading="lazy"></a><a href="images/career-iq-case.jpg"><img src="images/career-iq-case.jpg" alt="Hamilton service kit case" loading="lazy"></a><a href="images/career-iq-deck.jpg"><img src="images/career-iq-deck.jpg" alt="Hamilton 96-channel head pipetting from a reservoir" loading="lazy"></a><a href="images/career-iq-artel.jpg"><img src="images/career-iq-artel.jpg" alt="Artel MVS volume verification station" loading="lazy"></a></div>

<h2>3. Personalis · Lab Automation Process Engineer I</h2>
<p>Moved from servicing robots to programming them, for NGS library preparation in clinical genomics.</p>
<ul><li>Created new user interfaces and edited the code of the DNA and RNA library prep methods on Hamilton STARs, and built and tested a breakout method</li><li>Performed the performance qualification (PQ) of a new Hamilton STAR for a companion diagnostics (CDx) project and wrote the PQ report</li><li>Verified liquid classes with the Hamilton liquid verification kit</li><li>Trained lab operators on new methods for the Hamilton STARs and the Formulatrix Mantis, and worked with both vendors</li><li>Certified on the QIAsymphony SP (Qiagen) and Hamilton Venus Level I</li></ul>
<div class="tl certs"><a href="images/career-cert-qiagen.jpg"><img src="images/career-cert-qiagen.jpg" alt="Qiagen QIAsymphony SP training certificate" loading="lazy"></a><a href="images/career-cert-venus1.jpg"><img src="images/career-cert-venus1.jpg" alt="Hamilton Venus Software Training I certificate" loading="lazy"></a></div>

<h2>4. Hexagon Bio · Automation Engineer</h2>
<p>Owned liquid handler methods for a drug discovery lab: 50+ Hamilton methods run more than 300 times a month across 10 STARs, 2 Echos and 2 XY fillers, a Cellario-scheduled workcell, and training for 40+ scientists. Certified on Hamilton Venus Level II. The details are in the next section.</p>
<div class="tl certs"><a href="images/career-cert-venus2.jpg"><img src="images/career-cert-venus2.jpg" alt="Hamilton Venus Software Training II certificate" loading="lazy"></a></div>

<h2>5. DINYA DNA · Lab Automation Engineer (contract)</h2>
<p>Brought up a Hamilton STARlet from scratch for a new enzymatic DNA synthesis chemistry: deck layout, position teaching, iSWAP setup and plate definitions; 9 methods with the 1-, 8- and 384-channel heads; new liquid classes for 1 to 2 µL; and validation of a Formulatrix Tempest dispenser across 12 chips.</p>
<h1>Scientist-Centric Design at Hexagon Bio</h1>
{ps("In my role as a Lab Automation Engineer at Hexagon Bio, I developed over 50 custom methods and edited more than 200 deck images (eight examples are below). These methods were crafted with a singular goal in mind: to create solutions centered around scientists' needs and workflows. Each deck image, the first thing a scientist sees when they power on the robot, serves as a visual guide, showing where to place reagents and which labware to use. Every deck image, unique and meticulously designed, was paired with the Hamilton methods I developed in close collaboration with the scientists themselves.",
    "Through interviews and observations, I tailored each method to align seamlessly with their physical setups, operational habits, and workflows. Beyond functionality, safety was paramount: I thoughtfully arranged reagents and plates to minimize risks, ensuring that accidents like finger injuries in the lab were virtually eliminated. This scientist-centered approach wove together usability, efficiency, and safety, reflecting my dedication to thoughtful design.")}
<h2>Method Development Process</h2>
{L(2, "Method development process: scientist request, method development, teaching, testing, release")}
<p class="big">8 examples of decks I have developed (which are set on a Hamilton robot) and a small description of methods:</p>
{L(3, "Deck layouts: Chemical Genetics growth plate hitpicking, bead dispense, volume verification, NGS pooling")}
{L(4, "Deck layouts: WGS qPCR setup and dilution, PlasMORE dilution plating, Chemical Genetics PCR setup")}
{L(5, "Hamilton STARlet and STAR liquid handlers with dimensions")}
{ps("As part of my role, I prioritized safety around lab automation equipment, ensuring that all users could operate the systems confidently and without risk. I trained over 40 scientists and research associates on how to safely use Hamilton robotics systems, emphasizing proper handling techniques and safety protocols. This included step-by-step guidance running methods which I developed for them. Additionally, I replaced HEPA filters on the Hamilton equipment to maintain a sterile environment, particularly when working with BSL-2 microbes. This not only preserved the integrity of the experiments but also protected scientists from potential toxic exposure. My focus on creating a safe and efficient working environment helped foster trust and reliability in the lab's automated workflows.")}
{L(6, "Current state of the laboratory: method runs per machine over 30 days and the liquid handlers with their users")}
{L(7, "Personal contributions: 250 of the lab's method runs in 30 days were methods I developed")}
{L(8, "XY filler programmed for the NPC and STE teams, with custom caps")}
{L(9, "XY filler challenges and findings: over-dispensing by 3.5 percent, solved with gravimetric measurement")}
<p class="cap">Picture of XY filler: testing different media dispense</p>
<div class="split">{L(14, "XY filler in a fume hood dispensing media into bottles")}<div>{L(1, "Bottles of media in racks")}{L(17, "Bottles of media in racks, side view")}</div></div>
{ps("To verify that the XY filler was dispensing the correct amount of liquid, I tested it on over 1,000 bottles with different types of media.",
    "After dispensing from the XY filler, the next step was to get the media out and dispense it into plates. Below you can see how I taught it on the robot, developed a method for it on the Hamilton, and then ran it with real samples.")}
{L(15, "3D deck view of the Hamilton method that moves media from bottles into plates")}
{ps("At Hexagon, as well as other companies I worked for, we had a workcell. What is a workcell, you may ask? It is typically a robotic piece of hardware integrated with automation systems, designed to streamline repetitive tasks, enhance precision, and ensure safety in laboratory or industrial workflows. Most workcells, even in leading companies like Ginkgo Bioworks, often use HighRes Biosolutions hardware, with Cellario being the software of choice to operate and manage these systems efficiently. I hold the certification to operate it, which usually costs $7.5k.")}
{L(19, "Machines on the workcell: two Hamilton STARlets, two HiG centrifuges, plate sealer and peeler, Unchained Lunatic, capper and decapper, twenty Inheco incubator shakers; Cellario scheduling software")}
<div class="side"><p>Another robot I worked with, called Mantis, is used mostly for micro dispensing, great for mRNA vaccine delivery.</p>{L(11, "Cartoon mantis saying: I'm a Mantis!")}</div>
{ps("I gave a workshop about lab automation at BioPunk Society in San Francisco and at the SilkRoad Innovation Hub in Palo Alto during TechCrunch week. I enjoy teaching people how to use robots and running interactive workshops.")}
<div class="pair">{L(10, "Presenting AI can improve lab automation and biotech on stage")}{L(13, "Workshop audience at the SilkRoad Innovation Hub")}</div>
<div class="pair">{L(12, "Workshop attendees gathered around a demo at BioPunk Society")}{L(16, "Liquid handling demo setup at BioPunk Society")}</div>
<h2>Photos</h2>
<div class="grid"><a href="images/lab-g01.jpg"><img src="images/lab-g01.jpg" alt="Lab automation photo 1" loading="lazy"></a><a href="images/lab-g02.jpg"><img src="images/lab-g02.jpg" alt="Lab automation photo 2" loading="lazy"></a><a href="images/lab-g03.jpg"><img src="images/lab-g03.jpg" alt="Lab automation photo 3" loading="lazy"></a><a href="images/lab-g04.jpg"><img src="images/lab-g04.jpg" alt="Lab automation photo 4" loading="lazy"></a><a href="images/lab-g05.jpg"><img src="images/lab-g05.jpg" alt="Lab automation photo 5" loading="lazy"></a><a href="images/lab-g06.jpg"><img src="images/lab-g06.jpg" alt="Lab automation photo 6" loading="lazy"></a><a href="images/lab-g07.jpg"><img src="images/lab-g07.jpg" alt="Lab automation photo 7" loading="lazy"></a><a href="images/lab-g08.jpg"><img src="images/lab-g08.jpg" alt="Lab automation photo 8" loading="lazy"></a><a href="images/lab-g09.jpg"><img src="images/lab-g09.jpg" alt="Lab automation photo 9" loading="lazy"></a><a href="images/lab-g10.jpg"><img src="images/lab-g10.jpg" alt="Lab automation photo 10" loading="lazy"></a><a href="images/lab-g11.jpg"><img src="images/lab-g11.jpg" alt="Lab automation photo 11" loading="lazy"></a><a href="images/lab-g12.jpg"><img src="images/lab-g12.jpg" alt="Lab automation photo 12" loading="lazy"></a><a href="images/lab-g13.jpg"><img src="images/lab-g13.jpg" alt="Lab automation photo 13" loading="lazy"></a><a href="images/lab-g14.jpg"><img src="images/lab-g14.jpg" alt="Lab automation photo 14" loading="lazy"></a><a href="images/lab-g15.jpg"><img src="images/lab-g15.jpg" alt="Lab automation photo 15" loading="lazy"></a><a href="images/lab-g16.jpg"><img src="images/lab-g16.jpg" alt="Lab automation photo 16" loading="lazy"></a><a href="images/lab-g17.jpg"><img src="images/lab-g17.jpg" alt="Lab automation photo 17" loading="lazy"></a><a href="images/lab-g18.jpg"><img src="images/lab-g18.jpg" alt="Lab automation photo 18" loading="lazy"></a><a href="images/lab-g19.jpg"><img src="images/lab-g19.jpg" alt="Lab automation photo 19" loading="lazy"></a><a href="images/lab-g20.jpg"><img src="images/lab-g20.jpg" alt="Lab automation photo 20" loading="lazy"></a><a href="images/lab-g21.jpg"><img src="images/lab-g21.jpg" alt="Lab automation photo 21" loading="lazy"></a><a href="images/lab-g22.jpg"><img src="images/lab-g22.jpg" alt="Lab automation photo 22" loading="lazy"></a><a href="images/lab-g23.jpg"><img src="images/lab-g23.jpg" alt="Lab automation photo 23" loading="lazy"></a><a href="images/lab-g24.jpg"><img src="images/lab-g24.jpg" alt="Lab automation photo 24" loading="lazy"></a><a href="images/lab-g25.jpg"><img src="images/lab-g25.jpg" alt="Lab automation photo 25" loading="lazy"></a><a href="images/lab-g26.jpg"><img src="images/lab-g26.jpg" alt="Lab automation photo 26" loading="lazy"></a><a href="images/lab-g27.jpg"><img src="images/lab-g27.jpg" alt="Lab automation photo 27" loading="lazy"></a><a href="images/lab-g28.jpg"><img src="images/lab-g28.jpg" alt="Lab automation photo 28" loading="lazy"></a><a href="images/lab-g29.jpg"><img src="images/lab-g29.jpg" alt="Lab automation photo 29" loading="lazy"></a><a href="images/lab-g30.jpg"><img src="images/lab-g30.jpg" alt="Lab automation photo 30" loading="lazy"></a><a href="images/lab-g31.jpg"><img src="images/lab-g31.jpg" alt="Lab automation photo 31" loading="lazy"></a><a href="images/lab-g32.jpg"><img src="images/lab-g32.jpg" alt="Lab automation photo 32" loading="lazy"></a><a href="images/lab-g33.jpg"><img src="images/lab-g33.jpg" alt="Lab automation photo 33" loading="lazy"></a><a href="images/lab-g34.jpg"><img src="images/lab-g34.jpg" alt="Lab automation photo 34" loading="lazy"></a><a href="images/lab-g35.jpg"><img src="images/lab-g35.jpg" alt="Lab automation photo 35" loading="lazy"></a><a href="images/lab-g36.jpg"><img src="images/lab-g36.jpg" alt="Lab automation photo 36" loading="lazy"></a><a href="images/lab-g37.jpg"><img src="images/lab-g37.jpg" alt="Lab automation photo 37" loading="lazy"></a><a href="images/lab-g38.jpg"><img src="images/lab-g38.jpg" alt="Lab automation photo 38" loading="lazy"></a><a href="images/lab-g39.jpg"><img src="images/lab-g39.jpg" alt="Lab automation photo 39" loading="lazy"></a></div>
<h2>Videos</h2>
<div class="grid vids"><video controls muted playsinline preload="none" poster="images/lab-v01.jpg" src="videos/lab-v01.mp4"></video><video controls muted playsinline preload="none" poster="images/lab-v02.jpg" src="videos/lab-v02.mp4"></video><video controls muted playsinline preload="none" poster="images/lab-v04.jpg" src="videos/lab-v04.mp4"></video><video controls muted playsinline preload="none" poster="images/lab-v05.jpg" src="videos/lab-v05.mp4"></video><video controls muted playsinline preload="none" poster="images/lab-v06.jpg" src="videos/lab-v06.mp4"></video><video controls muted playsinline preload="none" poster="images/lab-v07.jpg" src="videos/lab-v07.mp4"></video><video controls muted playsinline preload="none" poster="images/lab-v08.jpg" src="videos/lab-v08.mp4"></video><video controls muted playsinline preload="none" poster="images/lab-v09.jpg" src="videos/lab-v09.mp4"></video></div>
<div class="side"><p>Thank you for reading. The full list of methods I developed at Hexagon Bio is below.</p>{L(20, "Ainur working at a lab automation workstation")}</div>
<h2>Methods I Developed</h2>
<ul class="cols">{mlist}</ul>
""", cls="sq")

# ---------- OpenLabAI ----------
layers = [
 ("Structured tools, never raw hardware",
  "The agent can only call a fixed set of tools, such as <code>read_deck</code>, <code>create_protocol</code>, <code>upload_protocol</code> and <code>start_run</code>. It has no other way to reach an instrument."),
 ("The request is validated before a file is written",
  "Protocol names, well references, step types, volumes, mix cycles and deck slots are each checked. Volumes are compared with the pipette's capacity. If anything is off, nothing is written."),
 ("The protocol is checked before anything moves",
  "On the Opentrons OT-2, uploading sends the protocol to the robot for its own analysis and creates a run that sits idle. A second check compares the analysed commands with deck limits. With PyLabRobot, the plan is first simulated with tip and volume tracking, which catches aspirating liquid that is not there or reusing a tip."),
 ("A person approves every motion",
  "Any tool that moves the robot refuses unless it is called with <code>confirm=true</code>, which stands for a named person approving that specific run. Pause and stop are never gated, because they only make the robot safer. In Slack, the approver's identity is recorded and a lab can require a second person."),
 ("Checks fail closed",
  "If the robot's analysis timed out, produced no commands, or the constraint checks could not load, the answer is \"do not start\". A check that could not run never counts as a check that passed."),
 ("The approval is tied to the exact protocol",
  "The PyLabRobot connector's approval token is a hash of the plan and of the commands it generates, so what was approved is what runs. The OT-2 path records the SHA-256 of the uploaded file."),
 ("Every action is written to an audit log",
  "Home, start, pause, resume and stop are logged with the operator and the protocol hash, so a result can be traced back to exactly what ran and who approved it."),
 ("Monitoring and recovery go through a person",
  "<code>get_run_status</code> reports the robot's errors and the safe next actions for the run's state. After a failure it sends someone to look at the deck. It never retries on its own."),
]
status = [
 ("Opentrons OT-2", "Opentrons HTTP API", "Plan, validate, upload, robot analysis, approve, run, monitor", "Partly verified on a physical OT-2; execution path tested against a simulated robot"),
 ("Hamilton STAR / STARlet", "PyLabRobot", "Generate a protocol and simulate it", "Simulation only; not yet run on a physical Hamilton"),
 ("Beckman Biomek", "COM automation", "Read the deck and generate a method file for review", "Not verified on hardware"),
 ("HighRes Cellario", "Cellario API", "Schedule runs and read device and queue status", "Not verified on hardware"),
]
page("openlabai.html", "OpenLabAI", f"""
<h1>OpenLabAI: how the guardrails work</h1>
<p class="lede">An open-source framework that lets an AI agent plan an experiment and run it on lab robots, without ever letting the agent move hardware on its own.</p>
{ps("Scientists often wait on an automation engineer for every protocol change, or have to learn each vendor's software. I was that engineer for years. OpenLabAI lets a scientist describe an experiment in plain language; an agent turns it into a protocol, and a set of guardrails decides whether and when the robot moves.",
    "The design rule is simple: the agent can plan anything, but it can only act through tools that validate the request, check it against the robot, wait for a person to approve, and record what ran.")}
<div class="flow"><div>Scientist's request</div><i>→</i><div>Agent plans</div><i>→</i><div>Validate</div><i>→</i><div>Robot analysis or simulation</div><i>→</i><div class="gate">Human approval</div><i>→</i><div>Robot runs</div><i>→</i><div>Audit log</div></div>
<h2>The eight layers</h2>
<ol class="steps">{"".join(f"<li><b>{t}</b><span>{d}</span></li>" for t, d in layers)}</ol>
<h2>What works on which instrument</h2>
{ps("I would rather be exact about this than impressive. The table says what each connector does today and how far it has been verified.")}
<div class="tablewrap"><table><tr><th>Instrument</th><th>Connection</th><th>What the agent can do</th><th>Verification</th></tr>
{"".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in status)}</table></div>
<h2>What the guardrails do not do</h2>
<ul><li><b>They do not know the biology.</b> They check volumes, tips and deck layout. Whether a run is scientifically right is still decided by the scientist's acceptance criteria.</li>
<li><b>The approval flag is passed by the agent.</b> The next step is approval the server verifies from outside the agent, such as the Slack button, so the agent cannot approve its own run.</li>
<li><b>Some layers are in review.</b> Fail-closed checks, request validation and the gates on homing and resuming are in an open pull request, not yet merged.</li></ul>
<h2>Code</h2>
{ps('OpenLabAI is MIT-licensed and tested in CI on every change: <a href="https://github.com/nygmeta/OpenLabAI">github.com/nygmeta/OpenLabAI</a>. The guardrail changes described above are in <a href="https://github.com/nygmeta/OpenLabAI/pull/3">pull request 3</a>.')}
""")

# ---------- Humanoids ----------
page("humanoids.html", "Humanoids", f"""
<h1>Humanoid Robots for the Lab</h1>
<h2>What</h2>
{ps("I am building humanoid robotics systems for laboratory environments. The approach starts with human teleoperation to perform real-world laboratory tasks and generate high-quality datasets that can be used to develop increasingly autonomous robotic capabilities.")}
<h2>Why</h2>
{ps("Scientists spend a significant portion of their time on repetitive, manual, and sometimes hazardous tasks. Humanoid robots can operate within existing laboratory infrastructure, improving safety, reducing operational bottlenecks, and letting researchers focus on higher-value scientific work.")}
<blockquote>“Ad astra per aspera.”<br><small>Through hardships to the stars.</small></blockquote>
<img src="{imgs('humanoid')[0]}" alt="">
<div class="clips"><video controls muted playsinline preload="none" poster="images/humanoid-v1.jpg" src="videos/humanoid-v1.mp4"></video><video controls muted playsinline preload="none" poster="images/humanoid-v2.jpg" src="videos/humanoid-v2.mp4"></video><video controls muted playsinline preload="none" poster="images/humanoid-v3.jpg" src="videos/humanoid-v3.mp4"></video></div>
""")

# ---------- Retina Chip ----------
page("retina-chip.html", "Retina Chip", """
<h1>Retina Chip</h1>
<p>This is a project I worked on with a visual neuroscience collaborator. We explored an organ-on-a-chip approach for neuroscience, starting with the eye: keep a small piece of retina alive on a chip, record how it responds electrically to light, and use a computational model to read what each group of cells is doing. This page is about the technology.</p>
<h2>Why the retina</h2>
<p>The retina is part of the central nervous system, and it is the easiest part to reach. It answers a flash of light with a small, repeatable electrical signal, so it can be tested without guessing what the tissue is "thinking". Most drug screens look at single cells or single targets and miss how a whole network of neurons behaves together. An electrical recording from intact tissue captures that network-level behavior.</p>
<h2>The chip: ex-vivo ERG</h2>
<div class="pair"><img src="images/retina-chip.png" alt="Cross-section drawing of the retina chip with a piece of retina placed in a sample well" loading="lazy"><p>An electroretinogram (ERG) is a recording of the retina's electrical response to light. In the clinic it is recorded from the surface of a living eye. On the chip it is recorded ex vivo: a small piece of retina sits in a sample well between electrodes, is kept alive with solution, and is stimulated with a brief flash of light. The drawing shows the chip in cross-section, with the sample wells in the middle and a piece of retina placed in one of them.</p></div>
<p>The same approach can work with tissue from animal models, donated human retina, lab-grown retinal organoids or cultured cells. Because the tissue is on a chip, compounds can be added directly and the response of specific cell groups can be studied in isolation. Recording from a living eye (in vivo) remains the better choice for studies that follow the same subject over weeks or months.</p>
<h2>The signal</h2>
<div class="pair"><img src="images/retina-erg.png" alt="Typical ERG trace: response in microvolts over 1.75 seconds after a flash of light" loading="lazy"><p>The trace shows a typical response to a 1 millisecond flash of bright light, measured in microvolts. It looks like one curve, but it is the sum of several cell groups responding together:</p></div>
<ul><li><b>a-wave</b>: the photoreceptors, the cells that detect light</li><li><b>b-wave</b>: the bipolar cells, the interneurons that pass the signal on</li><li><b>Müller component</b>: the glial support cells</li><li><b>c-wave</b>: the pigmented epithelium that supports the photoreceptors</li><li><b>Oscillatory potentials</b>: fast ripples from the inner retina</li></ul>
<p>In a raw recording these components overlap and cannot be read off separately.</p>
<h2>The model</h2>
<p>The computational model uses biological knowledge of the retina to separate the recording into its components. It simulates each cell group's contribution, adds them together, and adjusts its parameters until the simulated trace matches the recorded one. The fitted parameters are the readout: amplitude terms (k1 to k10) describe how strongly each cell population responds and how the populations drive each other, and time constants (tA, tB, tM, tC) describe how fast each component is.</p>
<img src="images/retina-model-healthy.png" alt="Healthy retina: recorded ERG, simulated ERG, the separated a-wave, b-wave, Müller and c-wave components, and the fitted parameter values" loading="lazy">
<p class="cap">Healthy retina. Left: the recorded ERG. Middle: the simulated ERG and its separated components. Right: the fitted parameters.</p>
<h2>Reading a disease from the parameters</h2>
<p>X-linked retinoschisis (XLRS) is an inherited disease that damages the retina early in life. When the model is fitted to a recording from an XLRS retina, two parameters move clearly, and both agree with published results on this disease:</p>
<ul><li><b>The b-wave is smaller</b>: k3 falls from 7.22 in the healthy fit to 2.35</li><li><b>The a-wave is slower</b>: the time constant tA rises from 15.36 to 71.52</li></ul>
<img src="images/retina-model-xlrs.png" alt="XLRS retina: recorded ERG with a reduced b-wave, the simulated ERG overlaid, separated components, and fitted parameter values" loading="lazy">
<p class="cap">XLRS retina. The recorded trace (black) and the simulated trace (red) overlap, and the b-wave is visibly reduced.</p>
<p>The idea extends to other eye diseases, because each one affects different cells and therefore different parameters. This is the mapping we worked from:</p>
<div class="tablewrap"><table><thead><tr><th>Disease</th><th>Cells affected</th><th>ERG component</th><th>Model parameters</th><th>Recording type</th></tr></thead><tbody>
<tr><td>Glaucoma</td><td>Retinal ganglion cells</td><td>Oscillatory potentials</td><td>k7, k8, k9, tO</td><td>Pattern ERG, multifocal ERG</td></tr>
<tr><td>Diabetic retinopathy</td><td>Photoreceptors, bipolar cells, Müller glia, pigmented epithelium</td><td>a-wave, b-wave, c-wave, Müller</td><td>k1 to k6, tA, tB, tC, tM</td><td>Full-field ERG, multifocal ERG</td></tr>
<tr><td>Age-related macular degeneration</td><td>Photoreceptors, pigmented epithelium</td><td>a-wave, c-wave</td><td>k1, k2, k5, tA, tC</td><td>Full-field ERG, multifocal ERG</td></tr>
<tr><td>Inherited retinal dystrophies</td><td>Photoreceptors</td><td>a-wave</td><td>k1, k2, tA</td><td>Full-field ERG</td></tr>
</tbody></table></div>
<h2>Where it could go</h2>
<ul><li><b>Retinitis pigmentosa</b>: the next disease model planned after XLRS, a family of degenerations linked to oxidative stress in the outer retina</li><li><b>Combining function with structure</b>: joining the ERG model with deep learning models of retinal images (fundus photographs and optical coherence tomography), so one readout covers both how the retina works and how it looks</li><li><b>Live imaging on the chip</b>: calcium and neurotransmitter sensors read with a camera, to watch individual cells while the electrical signal is recorded</li><li><b>Beyond the eye</b>: the same idea, recording network-level electrical activity and decoding it with a model, applies to other neural tissue, for example recordings from multi-electrode arrays</li></ul>
""", cls="sq")

# ---------- Nur Lighting + Ozone ----------
nur = imgs("nur")
comps = [("LED Current Control", "Regulates the current flowing to the LEDs using transistors and a current-sense amplifier (INA180B), keeping illumination stable for plant growth."),
         ("Light Meter", "A photoresistor or light sensor measures ambient light so the microcontroller can adjust LED intensity to the sunlight available."),
         ("36 V to 12 V Buck Converter", "Steps a 36 V input down to a stable 12 V supply, improving efficiency and protecting components from overvoltage."),
         ("Fan Control", "Drives cooling fans with transistors, adjusting speed from temperature readings to prevent overheating."),
         ("One-Wire Temperature Sensors (DS18B20)", "Monitor temperature inside the greenhouse so lighting and environment stay in the ideal range."),
         ("On/Off Timer Control", "Automates LED timing so plants get the light they need each day, calculating supplemental light from natural exposure."),
         ("ISP Header and UART", "The ISP header programs the Arduino microcontroller; UART provides serial communication for logging and debugging."),
         ("Reset Button and Voltage Sensing", "A manual reset plus a voltage-sensing circuit that monitors power levels to catch anomalies.")]
page("nur-lighting.html", "Nur Lighting", f"""
<h1>Nur Lighting</h1>
<p class="lede">A smart greenhouse lighting controller, designed from sophomore to senior year. <a href="https://nurlightingsystems.weebly.com/">Original project site</a></p>
{ps("As a sophomore, I came up with Nur Lighting to address a problem I observed in a greenhouse at Oak Creek. Tomato seedlings need at least 16 hours of light a day, and during the dim month of February the greenhouse lights had to run the full duration regardless of how much natural light was available. Club members turned the lamps off by hand when there was enough sun, but this was inconsistent and often harmed the plants.",
    "I designed a smarter system: a photoresistor senses light outside the greenhouse, and a microcontroller tracks the natural light received and calculates how much supplemental light the plants still need. If seedlings received only 3 hours of sun on a cloudy day, the system runs the LEDs for another 13 hours, lowering energy costs and removing manual work.",
    "I developed the idea with advice from Professor James Cassidy, Senior Instructor in Soil Physics and Organic Agriculture, and visited the Oak Creek greenhouse to study the existing setup. I kept refining the project through senior year, and it became a semi-finalist in the Smith College Women Entrepreneurship competition.",
    "My prototype was damaged in transit from Oregon to Boston. Five minutes before the competition began, I pulled a wire from an LED bracelet to repair it, and it worked just in time.")}
{gallery(nur[:3])}
<h2>Key Components</h2>
<ul>{"".join(f"<li><b>{a}.</b> {b}</li>" for a, b in comps)}</ul>
<h3>Sketches of Nur integrated with AI</h3>
{gallery(nur[3:6])}
<h2 id="ozone">Balancing Ozone Levels</h2>
<p class="lede">This project won 2nd place in an international physics competition in Paris.</p>
{ps("Ozone shields Earth from UV in the stratosphere but is a harmful pollutant near the ground. This uneven distribution causes two problems: depletion, which increases UV exposure, and excess, which causes air pollution and health risks.",
    "For excess ozone, fine water mists can capture and reduce local ozone concentrations in offices and cities, alongside public awareness: limiting outdoor activity on hot, windless days and sharing timely information.",
    "The project went further with a device to redistribute ozone where it is lacking: a steel capsule holding a porous catalyst such as silica gel, with heating and cooling, that converts oxygen into ozone when exposed to external radiation. The challenges are the need for high-energy radiation and environmental safety, so the design focused on simplifying the process and lowering cost while keeping efficiency high, which also makes it useful for wastewater treatment, air purification, and drinking water.")}
{gallery(nur[6:])}
""")

# ---------- Robotics ----------
rob = imgs("robotics")
page("robotics.html", "Robotics", f"""
<h1>Mechanical Engineering Projects</h1>
<h2>Aero Design Project</h2>
<p class="lede">Oregon State University · Instructor: Dr. Nancy Squires</p>
<ul><li><b>Focus:</b> fundamentals of aerodynamics, stability, and control</li>
<li><b>Outcome:</b> a scale model aircraft concept with a mid-mounted wing, streamlined fuselage, and tail fin optimized for directional stability</li>
<li><b>Skills:</b> CAD modeling and aerodynamic analysis; balancing lift, drag, and structure; iterative team design</li></ul>
{gallery(rob[:2])}
<h2>ME 250: Hole Puncher</h2>
{ps("In this introductory manufacturing and design course, I designed, prototyped, and built a mechanical hole puncher from scratch, using a CNC mill for precision drilling, a manual lathe for shaping metal rods, and bench tools such as a drill press and band saw. Selecting materials, holding tolerances, and troubleshooting design flaws sparked my passion for manufacturing.")}
{gallery(rob[2:4])}
<h2>ME 382: Mechanical Systems Design</h2>
{ps("Our team designed and built a remote-controlled robot within a 50 × 50 × 50 cm box and under $200 in materials to complete five tasks: sprint 5 m and back, climb three 5 cm steps, throw a ping-pong ball, kick a ball as far as possible, and retrieve a ball 5 m away. We integrated chassis, propulsion, and lifting mechanisms with motors and remote-control electronics, while managing time and budget. It was my real introduction to how mechanical, electrical, and control systems come together.")}
{gallery(rob[4:7])}
<h2>Senior Capstone: Robotic Drawer</h2>
{ps("As part of a larger Oregon State effort to build a humanoid testing lab, our team developed a robotic drawer with interchangeable handles and integrated sensors for testing how a humanoid robot opens drawers. We gathered stakeholder requirements, applied design for manufacturing and assembly, and built a working prototype that met the specifications.")}
{gallery(rob[7:])}
""")

# ---------- SpiderHarp ----------
sp = imgs("spider")
page("spiderharp.html", "SpiderHarp", f"""
<h1>SpiderHarp</h1>
<p class="lede">Undergraduate robotics research: turning mechanical vibrations into music.</p>
{ps("I studied mechanical engineering at Oregon State University from 2014 to 2018, one of a few students from Kazakhstan selected from 500 applicants for a scholarship, and earned more than $100,000 in scholarships over four years.",
    "After my freshman year I joined Professor Ross Hatton's lab. Orb-weaving spiders see poorly and rely on web vibrations to locate prey, predators, and mates, so web geometry and composition shape their behavior. We built artificial webs and computer models to understand how web structure affects vibration transmission.")}
<h2>2019 Guthman Competition Finalist Performance</h2>
<div class="video"><iframe src="https://www.youtube.com/embed/zdRVBMoHPr4" title="SpiderHarp performance" allowfullscreen loading="lazy"></iframe></div>
<h2>HWeekend: Walking Spider Robot</h2>
{ps("My first robot, built at OSU's Hardware Weekend as a freshman, was a small light-following robot. At the demo, the bright room made it spin in circles, and I didn't place.",
    "Inspired by the Hatton lab, I came back the next year with a plan, recruited mechanical and electrical engineers I had never met, and in 32 hours we built a walking spider robot with Klann-linkage legs from laser-cut and 3D-printed parts. It kept breaking apart, but eventually it walked, and we took 2nd place out of 30 teams.")}
{gallery(sp)}
""")

# ---------- Art ----------
art = imgs("art")
page("art.html", "Art", f"""
<h1>Art</h1>
<img src="{art[0]}" alt="">
<p><em>Atyrau, Kazakhstan, 1998. Both of my grandfathers were history professors. Behind me is the Shezhire, our family's genealogical tree.</em></p>
<h2>Secret Poetry</h2>
{ps("As a teenager I kept a secret poetry blog in Russian on Vkontakte called “Selling Feeling with Poetry.” I wrote poems inspired by the songs I listened to and the photos I stared at, paired with images and music. At that age I was inspired by Ludovico Einaudi.")}
<h2>Painting</h2>
{ps("I have loved drawing since I was a child, on walls, in books, everywhere.",
    "In 2019 I won 2nd place at the Genentech Art Competition in Hillsboro, Oregon, with a painting inspired by Le Petit Prince: the little prince reaching for a rose under a glowing crescent moon, meant to bring back the wonder of seeing the world through a child's eyes.",
    "Another piece depicts the struggle against pollution in our seas. My deepest heartbreak with the Caspian Sea is the helplessness of its animals, unable to save their environment from the pollution we create, so I painted mermaids swimming away in shock.")}
{gallery(art[1:])}
<blockquote>“The meaning of life is to find your gift. The purpose of life is to give it away.”<br><small>Pablo Picasso</small></blockquote>
""")

# ---------- About ----------
ab = imgs("about")
gens = ["Алаш (Alash)", "Жайлхан (Zhaylhan)", "Майхибі (Mayhibi)", "Жен (Zhen)", "Айыр Қалпақ (Aiyr Kalpak)", "Қазақ (Kazakh)", "Бек-Арыс (Bek-Aris)", "Алшын (Alshin)", "Алау-Батыр (Alau-Batyr)", "Құдуар (Kuduar)", "Адам Қожа (Adam Kozha)", "Естай (Estai)", "Беріш (Berish)", "Бейсейт (Beiseit)", "Есен (Esen)", "Женет (Zhenet)", "Өтен (Oten)", "Наурызбай (Nauryzbai)", "Барс (Bars)", "Жантелі (Zhanteli)", "Балуан (Baluan)", "Борібай (Boribay)", "Өлмесек-Божас (Olmesek-Bozhas)", "Иманалы (Imanaly), 1861–1923", "Нығымет (Nygmet), 1901–1960", "Ғинаятолла (Hinayatolla), 1934–2017", "Рустем (Rustem), my father", "Айдарбек (Aidarbek), my brother, and me, Ainur"]
page("about.html", "About", f"""
<h1>About</h1>
<p class="lede">My name, Ai-nur, means “Moon-Light Gift” in Kazakh.</p>
{ps("I am a mechanical engineer specializing in scaling high-throughput laboratories, integrating automation, and optimizing workflows to accelerate science in biotech and pharma. My work bridges engineering, automation, and design.",
    "Beyond engineering, I care about protecting the Caspian Sea's endangered biodiversity and supporting underrepresented communities in STEM. Whether longboarding, writing poetry, or painting, I see creativity as the spark for meaningful change.")}
{gallery(ab[:3])}
<h2>Awards</h2>
<ul><li>First President's Full Tuition Grant, awarded on competitive entry exams in math and physics; top 1% score (116/125) on Kazakhstan's Unified National Test, 2014</li>
<li>Full scholarship to the OSU INTO freshman program, one of 500 students selected across Kazakhstan, 2014</li>
<li>Women in Robotics Scholarship, Society of Women Engineers, 2015</li>
<li>HWeekend engineering and design competition, 2nd place, 2016</li>
<li>Eric and Janice Hoffman Opportunity Scholarship, 2018</li>
<li>Genentech Art Competition, 2nd place, 2019</li></ul>
<h2>Training and Certifications</h2>
<ul><li>Six Sigma Green Belt, Institute of Industrial and Systems Engineers, 2017</li>
<li>SACNAS Leadership Academy, 2018</li>
<li>Qiagen QIAsymphony Training Certificate</li>
<li>Hamilton Venus Programming, Levels I and II</li></ul>
{gallery(ab[3:])}
<h2>Twenty-eight generations by the Caspian Sea</h2>
{ps("In Kazakh culture it is essential to remember at least seven generations of ancestors. Thanks to my grandfather, a history professor, our family preserved the names of all 28 generations. The genealogy was written in 1946 by Sultan Rsaluly, chronicler of the Zhenet division, and supplemented in 1960 with the accounts of my great-grandfather Nygmet Imanuly.")}
<ol class="cols">{"".join(f"<li>{html.escape(g)}</li>" for g in gens)}</ol>
""")

with open(os.path.join(OUT, "style.css"), "w") as f:
    f.write(CSS)
print("built", sorted(os.listdir(OUT)))
