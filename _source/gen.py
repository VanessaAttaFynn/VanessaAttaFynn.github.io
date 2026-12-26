"""Generates the 4 pages + shared assets into /tmp/v3d/dist"""
import base64, os, subprocess

D = '/tmp/v3d/dist'
os.makedirs(D + '/assets', exist_ok=True)
subprocess.run(['npx', 'esbuild', 'src/main.js', '--bundle', '--minify', '--format=iife', '--target=es2020',
                '--legal-comments=none', f'--outfile={D}/assets/app.js'], check=True, cwd='/tmp/v3d')

# fonts are kept pre-embedded in fonts.css (Anton, Instrument Serif, Inter as base64 woff2)
fonts = open('/tmp/v3d/fonts.css').read()
open(f'{D}/assets/style.css', 'w').write(fonts + open('/tmp/v3d/src/style.css').read() + open('/tmp/v3d/src/pages.css').read())

NAV = [('Projects', 'projects.html', 'projects'), ('Leadership', 'leadership.html', 'leadership'),
       ('Teaching', 'teaching.html', 'teaching'), ('Research', 'research.html', 'research'), ('Education', 'education.html', 'education'), ('Unofficial', 'unofficial.html', 'unofficial'), ('Contact', '#contact', None)]

def chrome(page, title, dots, body, desc, pre=''):
    links = []
    for label, href, key in NAV:
        if page == 'home' and href.startswith('index.html#'): href = href[len('index.html'):]
        links.append(f'<a href="{href}"{" class=cur" if key == page else ""} data-label="{label}">{label}</a>')
    dot_html = ''.join(f'<a href="#{i}"><span>{l}</span></a>' for i, l in dots)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0d0403">
<link rel="stylesheet" href="assets/style.css?v=44">
</head>
<body data-page="{page}" data-title="{ {'home':'Vanessa','projects':'Projects','leadership':'Leadership','teaching':'Teaching','research':'Research','education':'Education','unofficial':'Playground','entry':'Playground'}[page] }">

<div id="loader">
  <div class="l-top"><span>VAF</span><span>Portfolio — 2026</span></div>
  <div class="l-mid">
    <div class="l-label">Initialising network</div>
    <div class="l-num" id="lnum">000</div>
  </div>
  <div class="loader-bar"><i></i></div>
</div>

<canvas id="gl"></canvas>
<div class="grain"></div>
<div class="cur-dot"></div><div class="cur-ring"></div>

<nav>
  <a href="{'#top' if page == 'home' else 'index.html'}" class="logo" data-label="Home">VAF<em>.</em></a>
  <div class="nav-links">
    {chr(10).join(links)}
  </div>
  <div class="pill"><i></i>Open to new roles</div>
</nav>

<aside class="hud">
  <div class="hud-sec"><b id="secnum">01</b> / <span id="sectot">06</span></div>
  <div class="hud-e"><span class="bolt">↯</span> <b id="energy">0.000</b> kWh <small>spent scrolling</small></div>
</aside>
<button class="sound-btn" id="sound" type="button" aria-pressed="false" aria-label="Toggle sound"><span class="sbars"><i></i><i></i><i></i><i></i></span><span class="s-label">Sound off</span></button>
<aside class="dots">{dot_html}</aside>

<main>
{body}
</main>

{pre}<script src="assets/app.js?v=44"></script>
</body>
</html>
'''

CONTACT_SUB = '''
<section class="contact" id="contact" data-s="{n}">
  <div class="kicker rv"><span class="idx">{idx}</span> Contact</div>
  <h2 class="display big" data-split>Open to Systems Developer <span class="o">and ML-adjacent roles</span> — <span class="serif">let's talk.</span></h2>
  <div class="cgrid three">
    <a class="rv" href="mailto:vattafynn.work@gmail.com"><small>Email</small><span>vattafynn.work@gmail.com</span></a>
    <a class="rv" href="https://github.com/VanessaAttaFynn" target="_blank" rel="noopener"><small>GitHub</small><span>github.com/VanessaAttaFynn</span></a>
    <a class="rv" href="https://linkedin.com/in/vanessa-atta-fynn" target="_blank" rel="noopener"><small>LinkedIn</small><span>linkedin/in/vanessa-atta-fynn</span></a>
  </div>
  <footer><span>Tantra Hill, Accra, Ghana</span><span>© 2026 Vanessa Atta-Fynn</span></footer>
</section>'''

def hero(kicker, h1, lede):
    return f'''
<section class="hero phero" id="top" data-s="0">
  <div class="hero-inner">
    <a href="index.html" class="back rv" data-label="Home">← Back home</a>
    <div class="kicker rv">{kicker}</div>
    <h1 class="display mega" data-split>{h1}</h1>
    <p class="lede rv">{lede}</p>
  </div>
  <div class="scroll-hint rv"><i></i>Scroll</div>
</section>'''

def stats(items):
    return '<div class="stats">' + ''.join(f'<div class="rv"><b data-count="{n}">0</b><span>{l}</span></div>' for n, l in items) + '</div>'

def tags(items):
    return '<div class="tags rv">' + ''.join(f'<span>{t}</span>' for t in items) + '</div>'

def prose(paras):
    return '<div class="prose glass rv">' + ''.join(f'<p>{p}</p>' for p in paras) + '</div>'

# ---------------- HOME ----------------
home_body = open('/tmp/v3d/src/home_main.html').read()
pages = {}
pages['home'] = chrome('home', 'Vanessa Atta-Fynn — Systems Developer',
    [('top', 'Intro'), ('about', 'About'), ('work', 'Work'), ('experience', 'Experience'), ('research', 'Research'), ('explore', 'Explore'), ('contact', 'Contact')],
    home_body, 'Vanessa Atta-Fynn — Systems Developer building enterprise software and researching energy-efficient machine learning.')

# ---------------- PROJECTS ----------------
p = hero('Projects', 'Selected &amp; full body <span class="serif">of work.</span>',
         "From a national regulator's compliance platform to a from-scratch research platform built for my university — the systems I've designed, built, and shipped, plus the ML work alongside it.")
p += f'''
<section class="proj left" id="rbss" data-s="1">
  <div class="col">
    <div class="kicker rv"><span class="idx">01</span> Day job · in production</div>
    <h2 class="display huge" data-split>NPRA Risk-Based Supervision System <img class="hlogo" src="assets/npra.png" alt="NPRA logo"></h2>
    <p class="tagline rv">The platform Ghana's National Pensions Regulatory Authority uses to supervise the pensions industry.</p>
    <ul class="features glass rv">
      <li><b>Submit regulatory returns</b><span>Corporate trustees, pension fund managers and custodians file their periodic returns online.</span></li>
      <li><b>Apply and get approvals</b><span>Applications move through a staged review with the regulator, from submission to decision.</span></li>
      <li><b>Risk-based supervision</b><span>NPRA reviews submissions, tracks compliance and assesses risk across the industry.</span></li>
      <li><b>One channel to the industry</b><span>The regulator surveys and communicates with regulated entities from one place.</span></li>
      <li><b>Guided from screen to screen</b><span>Built-in help and walkthroughs show users what to do on every page.</span></li>
      <li><b>My role</b><span>I maintain and extend the system in production, onsite at NPRA.</span></li>
    </ul>
    <div class="plinks rv"><span class="private">Private system · details on request</span></div>
  </div>
</section>

<section class="proj right" id="pde" data-s="2">
  <div class="col">
    <div class="badge rv">In development</div>
    <div class="kicker rv"><span class="idx">02</span> Day job · building now</div>
    <h2 class="display huge" data-split>Pensions Digital Ecosystem <img class="hlogo" src="assets/npra.png" alt="NPRA logo"></h2>
    <p class="tagline rv">NPRA's digital platform for pension scheme administration — with a mobile app for contributors.</p>
    <ul class="features glass rv">
      <li><b>Pensions in your pocket</b><span>Contributors will follow their pension information from their phones. I'm building the mobile app.</span></li>
      <li><b>Scheme administration</b><span>Corporate trustees manage their pension schemes in one platform.</span></li>
      <li><b>Returns made simple</b><span>Trustees generate, preview and download their regulatory returns straight from scheme data.</span></li>
      <li><b>Built for national scale</b><span>Designed to work with millions of member records.</span></li>
    </ul>
    <div class="plinks rv"><span class="private">Private system · details on request</span></div>
  </div>
</section>

<section class="proj left" id="ugabstracts" data-s="3">
  <div class="col">
    <div class="kicker rv"><span class="idx">03</span> Production system</div>
    <h2 class="display huge" data-split>UGAbstracts <img class="hlogo" src="assets/ug.png" alt="University of Ghana crest"></h2>
    <p class="tagline rv">A configurable review-management platform for conferences and research events.</p>
    {tags(['Yii2', 'PHP', 'Microsoft SQL Server', 'IIS'])}
    <figure class="shot tilt rv"><div class="shot-bar"><i></i><i></i><i></i><span>ugabstracts</span></div><div class="shot-body"><img src="assets/shots/ugabstracts.png" alt="UGAbstracts screenshot" loading="lazy" onerror="this.parentNode.classList.add('missing')"><div class="shot-ph"><b>Screenshot goes here</b><span>assets/shots/ugabstracts.png</span></div></div></figure>
    <ul class="features glass rv">
      <li><b>Fully customizable workflows</b><span>Set up your own review stages, tasks and hand-offs — without code changes.</span></li>
      <li><b>Role-based access</b><span>Admins, chairs, reviewers and authors each see only what they need.</span></li>
      <li><b>Rubric-based scoring</b><span>Criteria you define, applied consistently across every reviewer.</span></li>
      <li><b>Automatic conflict-of-interest detection</b><span>Reviewers never receive papers they shouldn't judge.</span></li>
      <li><b>Automatic reviewer assignment</b><span>Submissions are routed to the right reviewers.</span></li>
      <li><b>Proven in production</b><span>Ran a full university research conference end to end.</span></li>
    </ul>
    <div class="stats">
      <div class="rv"><b data-count="284">0</b><span>submissions processed</span></div>
      <div class="rv"><b class="word">Custom</b><span>fully configurable workflows</span></div>
      <div class="rv"><b class="word">Live</b><span>deployed on a production server</span></div>
    </div>
    <div class="plinks rv"><a class="lbtn" href="https://vps-xfmi.tail6c12fa.ts.net/site/login" target="_blank" rel="noopener">Live demo ↗</a><span class="private">Code private</span></div>
  </div>
</section>

<section class="proj right" id="dataforge" data-s="4">
  <div class="col">
    <div class="kicker rv"><span class="idx">04</span> Full platform, built for my university</div>
    <h2 class="display huge" data-split>DataForge</h2>
    {tags(['Yii2', 'PHP', 'Microsoft SQL Server', 'Windows VPS'])}
    <figure class="shot tilt rv"><div class="shot-bar"><i></i><i></i><i></i><span>dataforge</span></div><div class="shot-body"><img src="assets/shots/dataforge.png" alt="DataForge screenshot" loading="lazy" onerror="this.parentNode.classList.add('missing')"><div class="shot-ph"><b>Screenshot goes here</b><span>assets/shots/dataforge.png</span></div></div></figure>
    <p class="tagline rv">A competitions and research platform built for my university.</p>
    <div class="ps">
      <div class="glass rv"><small>The problem</small><p>Hackathons, challenges and datasets at my university were scattered across WhatsApp groups and department flyers. Students missed them, and organisers had no single place to run them.</p></div>
      <div class="glass rv"><small>The solution</small><p>DataForge brings it all into one verified place where students discover, join and compete — and lecturers keep it trustworthy.</p></div>
    </div>
    <ul class="features glass rv">
      <li><b>Competitions &amp; hackathons</b><span>Creators set submission limits, team sizes and who can enter. Each is approved before it goes live.</span></li>
      <li><b>Teams</b><span>Invite and accept to form a team, join several competitions, and teams close automatically when empty.</span></li>
      <li><b>Datasets</b><span>Publish datasets and preview CSV files right in the browser.</span></li>
      <li><b>Notebooks</b><span>View real Jupyter notebooks — code, notes and outputs — filtered by field, topic and tags.</span></li>
      <li><b>Discussions</b><span>An open space for questions and ideas, flagged until a moderator reviews them.</span></li>
      <li><b>Verified students only</b><span>Students sign in with their university email, then submit their student ID and proof of registration. An admin approves them before they can create or join anything.</span></li>
    </ul>
    <div class="plinks rv"><a class="lbtn" href="https://vps-xfmi.tail6c12fa.ts.net:8443/site/login" target="_blank" rel="noopener">Live demo ↗</a><a class="lbtn" href="https://github.com/VanessaAttaFynn/DataForge" target="_blank" rel="noopener">GitHub ↗</a></div>
  </div>
</section>

<section class="proj left" id="ml" data-s="5">
  <div class="col">
    <figure class="shot tilt rv"><div class="shot-bar"><i></i><i></i><i></i><span>ml-results</span></div><div class="shot-body"><img src="assets/shots/ml.png" alt="Applied ML & CV screenshot" loading="lazy" onerror="this.parentNode.classList.add('missing')"><div class="shot-ph"><b>Screenshot goes here</b><span>assets/shots/ml.png</span></div></div></figure>
    <div class="mlcard glass tilt rv">
      <div class="kicker"><span class="idx">05</span> Applied ML</div>
      <h2 class="display mid" data-split>VLM Image Captioning</h2>
      {tags(['EfficientNetB0', 'LSTM', 'Bahdanau Attention'])}
      <p>An image-captioning model pairing an EfficientNetB0 encoder with an LSTM decoder built entirely from scratch, using Bahdanau attention so the decoder learns which region of the image to focus on for each word it generates. Reached a BLEU-4 score of 0.179.</p>
      <div class="metric">BLEU-4 <b>0.179</b></div>
      <div class="plinks"><a class="lbtn" href="javascript:void(0)" title="Link coming soon">Live demo ↗</a><a class="lbtn" href="javascript:void(0)" title="Link coming soon">GitHub ↗</a></div>
    </div>
    <div class="mlcard glass tilt rv">
      <div class="kicker"><span class="idx">05</span> Applied ML</div>
      <h2 class="display mid" data-split>Loan Default Prediction</h2>
      {tags(['Random Forest', 'BorderlineSMOTE'])}
      <p>A classification model for predicting loan default, using BorderlineSMOTE rather than naive oversampling to address severe class imbalance near the decision boundary specifically. Achieved a ROC-AUC of 0.910.</p>
      <div class="metric">ROC-AUC <b>0.910</b></div>
      <div class="plinks"><a class="lbtn" href="javascript:void(0)" title="Link coming soon">Live demo ↗</a><a class="lbtn" href="javascript:void(0)" title="Link coming soon">GitHub ↗</a></div>
    </div>
    <div class="mlcard glass tilt rv">
      <div class="kicker"><span class="idx">05</span> Computer vision</div>
      <h2 class="display mid" data-split>Coin Segmentation &amp; Measurement</h2>
      {tags(['OpenCV', 'Thresholding', 'Region growing', 'K-means'])}
      <p>A classical computer-vision system that segments, counts and measures coins in images, comparing thresholding, region growing and K-means clustering.</p>
      <div class="plinks"><a class="lbtn" href="javascript:void(0)" title="Link coming soon">Live demo ↗</a><a class="lbtn" href="javascript:void(0)" title="Link coming soon">GitHub ↗</a></div>
    </div>
  </div>
</section>

<section class="proj right" id="tenant" data-s="6">
  <div class="col">
    <div class="badge rv">In progress · learning project</div>
    <div class="kicker rv"><span class="idx">06</span> Personal project</div>
    <h2 class="display huge" data-split>Tenant Management App</h2>
    {tags(['Django', 'SQLite', 'Python'])}
    {prose(["A management-only app (no client-facing side) for tracking tenants across a 3-room rental property, branded for my property under Fynn's Properties. It's also a deliberate excuse to properly learn Python and Django outside of a PHP-heavy day job.",
            "It generates downloadable, printable tenant agreements and receipts — signed physically, then filed against the tenant — and automates email notifications via Gmail. Part of the scope is also digitizing years of previous paper records into the same system."])}
  </div>
</section>
''' + CONTACT_SUB.format(n=7, idx='07')
pages['projects'] = chrome('projects', 'Projects — Vanessa Atta-Fynn',
    [('top', 'Intro'), ('rbss', 'NPRA RBSS'), ('pde', 'PDE'), ('ugabstracts', 'UGAbstracts'), ('dataforge', 'DataForge'), ('ml', 'Applied ML & CV'), ('tenant', 'Tenant app'), ('contact', 'Contact')],
    p, 'Projects by Vanessa Atta-Fynn — NPRA regulatory systems, the PDE mobile app, UGAbstracts, DataForge and applied ML.')

# ---------------- LEADERSHIP ----------------
l = hero('Leadership', 'Keeping a conference <span class="serif">on schedule.</span>',
         "In 2026 I was elected Chair of the Abstract Review Committee for my department's Postgraduate Research Conference &amp; Workshop — leading 17 postgraduate reviewers through 284 submissions, from the first plan to the final Book of Abstracts. During my MSc I was also course representative for two courses.")
l += f'''
<section class="proj left" id="role" data-s="1">
  <div class="col">
    <div class="kicker rv"><span class="idx">01</span> The role</div>
    <h2 class="display huge" data-split>Elected Chair</h2>
    {prose(["I was elected Chair of a 17-member Abstract Review Committee responsible for the conference's entire abstract pipeline: submission, peer review, selection, and the Book of Abstracts.",
            "Before any review began, I wrote the committee's Plan of Action and Terms of Reference and got them approved. As the work moved forward, I reported our progress to the conference's Advisory Committee and updated the plan on the feedback we received."])}
  </div>
</section>

<section class="proj right" id="team" data-s="2">
  <div class="col">
    <div class="kicker rv"><span class="idx">02</span> Leading the team</div>
    <h2 class="display big2" data-split>Seventeen reviewers, <span class="serif">one standard</span></h2>
    {prose(["I onboarded the committee, ran our weekly meetings, and walked everyone through how the review would work. Together we agreed the rubrics, the pass marks and the tools we would use, so every abstract was judged the same way.",
            "I organised and oversaw the double-blind peer review sessions — a two-stage pipeline of initial screening (plagiarism, theme and file checks) followed by an academic quality review — and kept the team moving until every review was in."])}
  </div>
</section>

<section class="proj left" id="pressure" data-s="3">
  <div class="col">
    <div class="kicker rv"><span class="idx">03</span> When things went wrong</div>
    <h2 class="display big2" data-split>Pressure, <span class="serif">handled</span></h2>
    {prose(["The submission portal opened late, so the deadline moved back two weeks — and about 80% of the 284 abstracts arrived on or around the new deadline, leaving only days to review them all.",
            "Midway through review, the plagiarism checker went down. I switched the team to a backup tool so screening could continue without losing time. I then coordinated with the Programmes Committee to allocate 150 oral and 134 poster slots, and delivered the Book of Abstracts before the conference opened."])}
  </div>
</section>

<section class="proj right" id="build" data-s="4">
  <div class="col">
    <div class="kicker rv"><span class="idx">04</span> The tools</div>
    <h2 class="display big2" data-split>Building what the team <span class="serif">needed</span></h2>
    {prose(['No existing tool fit the workflow we had agreed, so I built <a href="projects.html" data-label="Projects">UGAbstracts</a>, the review system the committee worked in, and a live scoring module that lecturers and panelists used to score presentations during the conference.'])}
    {stats([(284, 'abstracts received'), (257, 'abstracts accepted'), (504, 'reviews completed'), (17, 'reviewers led')])}
  </div>
</section>

<section class="proj left" id="courserep" data-s="5">
  <div class="col">
    <div class="kicker rv"><span class="idx">05</span> Course representative</div>
    <h2 class="display big2" data-split>The link between lecturers <span class="serif">and the class</span></h2>
    {prose(["During my MSc I was course representative for <b class=\"course\">Advanced Data Visualization</b>, taught by Prof. Kofi Sarpong Adu-Manu, and <b class=\"course\">Advanced Computer Vision</b>, taught by Prof. Ebenezer Owusu, Head of Department.",
            "I kept information flowing between lecturers and students, sent reminders, scheduled classes and exam timetables, and organised and oversaw peer review sessions."])}
  </div>
</section>

<section class="proj right" id="reflection" data-s="6">
  <div class="col">
    <div class="kicker rv"><span class="idx">06</span> Reflection</div>
    <h2 class="display big2" data-split>What it actually <span class="serif">took</span></h2>
    <p class="quote rv">Leading fellow students meant there was no authority to lean on — only preparation and follow-through. I tried to stay a step ahead: plans written before they were needed, decisions made together in the room, and problems solved before they became the team's problem. Most of what leadership looked like was invisible: the reminders, the rescheduling, and the quiet fixes that kept everyone else moving.</p>
  </div>
</section>
''' + CONTACT_SUB.format(n=7, idx='07')
pages['leadership'] = chrome('leadership', 'Leadership — Vanessa Atta-Fynn',
    [('top', 'Intro'), ('role', 'The role'), ('team', 'The team'), ('pressure', 'Pressure'), ('build', 'The tools'), ('courserep', 'Course rep'), ('reflection', 'Reflection'), ('contact', 'Contact')],
    l, 'Leadership — Chair of a 17-member conference abstract review committee, and MSc course representative.')

# ---------------- TEACHING ----------------
t = hero('Teaching', "Turning technical skills into <span class=\"serif\">other people's skills.</span>",
         "Alongside development work, I've taught seven students so far — six kids and one adult. I teach whatever I'm asked to.")
t += f'''
<section class="proj left" id="overview" data-s="1">
  <div class="col">
    <div class="kicker rv"><span class="idx">01</span> Overview</div>
    <h2 class="display big2" data-split>Two groups, <span class="serif">two goals</span></h2>
    <div class="groups">
      <div class="group glass tilt rv"><div class="gnum">01</div><h3>Kids (6)</h3><p>Coding fundamentals — HTML, CSS, JavaScript and Python — plus Microsoft Office, including Excel. Most of my teaching has been here.</p></div>
      <div class="group glass tilt rv"><div class="gnum">02</div><h3>Adults (1)</h3><p>MySQL and the basics of web technologies.</p></div>
    </div>
  </div>
</section>

<section class="proj right" id="case" data-s="2">
  <div class="col">
    <div class="kicker rv"><span class="idx">02</span> Case study</div>
    <h2 class="display big2" data-split>A six-week intensive, <span class="serif">built from scratch</span></h2>
    {prose(["My most recent engagement is a six-week course taken by four students aged roughly 12 to 18, covering both the Microsoft Office suite and Python, at three to four sessions a week.",
            "On top of teaching the course itself — with regular assignments, weekly project work and weekend practice sessions, usually one to two hours on Saturdays — I mentored each of them one-on-one, with custom slides and supplementary material. I walked them through installing their tools and finding their way around code editors and IDEs, then taught them to run and debug code on their own.", "I also taught them how to research the problems they hit — on Stack Overflow and similar forums — instead of leaning heavily on AI assistants while they're still beginners."])}
  </div>
</section>

<section class="proj left" id="approach" data-s="3">
  <div class="col">
    <div class="kicker rv"><span class="idx">03</span> Approach</div>
    <h2 class="display big2" data-split>Why this, alongside <span class="serif">everything else</span></h2>
    <p class="quote rv">Teaching forces a different discipline than building systems does: you can't ship something a student doesn't understand and call it done. It's the same instinct that shows up in the contextual help systems I've built at work — the belief that good documentation and good teaching are really the same skill, aimed at different audiences. I'm not tied to one age group or one subject — if I know it, I'll teach it.</p>
  </div>
</section>
''' + CONTACT_SUB.format(n=4, idx='04')
pages['teaching'] = chrome('teaching', 'Teaching — Vanessa Atta-Fynn',
    [('top', 'Intro'), ('overview', 'Overview'), ('case', 'Case study'), ('approach', 'Approach'), ('contact', 'Contact')],
    t, 'Teaching — coding, Microsoft Office and database training for kids and adults.')


# ---------------- RESEARCH ----------------
r = hero('Research', 'Predicting energy <span class="serif">before you spend it.</span>',
         "How much energy will it take to train a neural network — before you train it? That question started as my MSc thesis at the University of Ghana, defended in September 2026, and has grown into a line of papers with my supervisor, Prof. Kofi Sarpong Adu-Manu.")
r += f"""
<section class="proj left" id="question" data-s="1">
  <div class="col">
    <div class="kicker rv"><span class="idx">01</span> The question</div>
    <h2 class="display big2" data-split>Why predict it <span class="serif">at all?</span></h2>
    {prose(["Most energy figures for deep learning are measured after training has already happened. That's useful for reporting, but it doesn't help someone deciding whether an experiment is worth running in the first place.",
            "That decision matters most where compute is limited by power, not just budget. A planned geothermal-powered AI data center in Kenya, announced in 2024, had stalled by 2026 over grid capacity — a reminder that for many researchers on the continent, energy is the real constraint. An a priori predictor gives them an estimate from the model's design alone, before a single GPU-hour is spent."])}
    {stats([(2, 'papers under review'), (2, 'datasets: BUTTER-E &amp; EC-NAS'), (4, 'research questions'), (2, 'architecture families')])}
  </div>
</section>

<section class="proj right" id="review" data-s="2">
  <div class="col">
    <div class="kicker rv"><span class="idx">02</span> Paper 01 — Systematic review</div>
    <h2 class="display big2" data-split>Mapping what we can predict <span class="serif">and what we can't</span></h2>
    <div class="paper wide rv"><div class="pidx">Paper 01</div><p>"A Priori Energy Prediction for Neural Network Training: A Systematic Review of Methods, Measurement Fidelity, and Generalizability"</p><span class="status">Under review</span> <span class="venue">Sustainable Computing: Informatics and Systems</span></div>
    <p class="sub rv">A PRISMA 2020 systematic review of methods that predict neural network training energy before training — how they're built, how reliably their ground truth is measured, and how far their results carry to new models and hardware.</p>
    <div class="findings">
      <div class="glass rv"><i>01</i><b>Inference, not training</b><span>Most existing a priori predictors estimate inference energy. Very few target training.</span></div>
      <div class="glass rv"><i>02</i><b>CNNs dominate</b><span>The literature is concentrated on convolutional networks, leaving other families thinly covered.</span></div>
      <div class="glass rv"><i>03</i><b>Two design camps</b><span>Predictors split between layer-wise decomposition and whole-architecture regression.</span></div>
      <div class="glass rv"><i>04</i><b>Generalization is untested</b><span>Few studies check whether a predictor still holds on an architecture family it wasn't trained on.</span></div>
    </div>
    <p class="note rv"><b>Measurement fidelity:</b> software power meters can underestimate wall-socket energy by 20–30% (Fischer et al.) — so the ground truth many predictors learn from is itself biased.</p>
  </div>
</section>

<section class="proj left" id="calenergy" data-s="3">
  <div class="col">
    <div class="kicker rv"><span class="idx">03</span> Paper 02 — Prediction framework</div>
    <h2 class="display huge" data-split>CAL-ENERGY</h2>
    <div class="paper wide rv"><div class="pidx">Paper 02</div><p>"CAL-ENERGY: Calibration- and Domain-Aware A Priori Prediction of Neural Network Training Energy"</p><span class="status">Under review</span> <span class="venue">Sustainable Computing: Informatics and Systems</span></div>
    <div class="eq glass rv"><div class="eq-f">E <em>=</em> P <em>×</em> D</div><p>Instead of predicting energy directly, CAL-ENERGY predicts average power and training duration separately, then recomposes them. Splitting the two lets a known measurement-bias correction be applied to power alone — where the bias actually lives.</p></div>
    {prose(["The model works from a family-agnostic feature set — parameter count, depth, FLOPs, batch size, epochs and a hardware-utilization proxy — so the same predictor applies to both MLPs (BUTTER-E) and CNNs (EC-NAS) without a layer-by-layer encoding.",
            "Its second component, CAL-GATE, is an applicability check: it flags a prediction as untrustworthy when a request falls outside the model's training support, measured by nearest-neighbor distance to calibration data, or involves an unseen architecture family or hardware."])}
    <div class="label rv" style="margin-top:40px">Research questions</div>
    <div class="rqs">
      <div class="rv"><i>RQ1</i><b>Generalization</b><span>Train on one architecture family, test on the withheld other.</span></div>
      <div class="rv"><i>RQ2</i><b>Transferability</b><span>Train on one GPU class, test on others.</span></div>
      <div class="rv"><i>RQ3</i><b>Bias correction</b><span>Does correcting measurement bias improve pooling across datasets?</span></div>
      <div class="rv"><i>RQ4</i><b>Decomposition</b><span>Does predicting power and duration separately beat predicting energy directly?</span></div>
    </div>
  </div>
</section>

<section class="proj right" id="caltransfer" data-s="4">
  <div class="col">
    <div class="kicker rv"><span class="idx">04</span> Paper 03 — Under review</div>
    <h2 class="display huge" data-split>CAL-TRANSFER</h2>
    <div class="paper wide rv"><div class="pidx">Paper 03</div><p>"Few-Shot Cross-GPU Calibration for Neural Network Training Energy Prediction"</p><span class="status">Under review</span> <span class="venue">Springer Nature</span></div>
    <p class="quote rv">When a predictor moves to a new GPU, how few measured runs does it take to recalibrate it?</p>
    <p class="note rv"><b>Builds on CAL-ENERGY:</b> CAL-ENERGY can flag when a request involves hardware it hasn't seen. CAL-TRANSFER adapts the predictor to that new GPU using only a handful of measured runs.</p>
  </div>
</section>

<section class="proj left" id="next" data-s="5">
  <div class="col">
    <div class="kicker rv"><span class="idx">05</span> What's next</div>
    <h2 class="display big2" data-split>Better data <span class="serif">for better predictions</span></h2>
    <div class="groups">
      <div class="group glass tilt rv"><div class="badge">In progress</div><h3>A transferability dataset</h3><p>Building a dataset to test CAL-ENERGY's cross-hardware and cross-architecture claims empirically. Architecture families are chosen by evidence of how they consume energy — not at random — and the shared features are the ones that drive energy most.</p></div>
      <div class="group glass tilt rv"><div class="badge alt">Planned</div><h3>A data-limitations audit</h3><p>An audit of public neural-network energy datasets: what they skew toward (often CO₂ estimates), and which fields they're missing that would explain how components drive energy.</p></div>
    </div>
  </div>
</section>
""" + CONTACT_SUB.format(n=6, idx='06')
pages['research'] = chrome('research', 'Research — Vanessa Atta-Fynn',
    [('top', 'Intro'), ('question', 'The question'), ('review', 'Systematic review'), ('calenergy', 'CAL-ENERGY'), ('caltransfer', 'CAL-TRANSFER'), ('next', "What's next"), ('contact', 'Contact')],
    r, 'Research — a priori prediction of neural network training energy: systematic review, CAL-ENERGY and CAL-TRANSFER.')


# ---------------- THE PLAYGROUND (unofficial.html) + ENTRY DETAIL PAGE (entry.html) ----------------
# Cards are NOT written here: they are built in the browser from playground/entries.js,
# which the private Playground editor writes. Never overwrite the live entries.js from here.
import shutil
os.makedirs(f'{D}/playground', exist_ok=True)
shutil.copy('/tmp/v3d/src/pg-core.js', f'{D}/playground/pg-core.js')
PG_PRE = ('<script src="playground/pg-core.js?v=44"></script>\n'
          '<script>document.write(\'<script src="playground/entries.js?t=\' + Date.now() + \'"><\\/script>\')</script>\n')
u = f"""
<section class="hero pg-hero" id="top" data-s="0">
  <div class="pg-media" id="pgMedia"></div>
  <div class="hero-inner pg-hero-inner">
    <div class="kicker rv">The Playground</div>
    <div class="pg-lab rv" id="pgLab"></div>
    <h1 class="display pg-title rv" id="pgTitle"></h1>
    <p class="lede pg-sub rv" id="pgSub"></p>
    <div class="pg-actions rv"><button type="button" class="pg-btn" id="pgGo">Explore →</button><a href="#collection" class="pg-btn ghost">See everything ↓</a></div>
  </div>
  <div class="pg-ctrl rv"><div class="pg-dots" id="pgDots"></div><button type="button" class="pg-arrow" id="pgPrev" aria-label="Previous">←</button><button type="button" class="pg-arrow" id="pgNext" aria-label="Next">→</button></div>
</section>

<section class="pg-coll" id="collection" data-s="1">
  <div class="kicker rv">Unofficial</div>
  <h2 class="display big2" data-split>Explore my <span class="serif">little universe.</span></h2>
  <p class="pg-tag rv">Things I make, things I love, and things I dream of.</p>
  <div class="pg-bar rv">
    <label class="pg-search"><span>⌕</span><input id="pgQ" type="search" placeholder="Search experiments, essays, papers…" autocomplete="off"></label>
    <select id="pgSort" aria-label="Sort"><option value="new">Newest</option><option value="old">Oldest</option><option value="az">A → Z</option><option value="feat">Featured first</option></select>
  </div>
  <div class="pg-cats rv" id="pgCats"></div>
  <div class="pg-count" id="pgCount"></div>
  <div class="pg-grid" id="pgGrid"></div>
  <p class="pg-empty" id="pgEmpty" hidden>Nothing here yet… but give it time.</p>
</section>
""" + CONTACT_SUB.format(n=2, idx='02') + """
<div class="pg-veil" id="pgVeil"></div>
<aside class="pg-drawer" id="pgDrawer" data-lenis-prevent aria-label="Entry preview">
  <button type="button" class="pg-arrow pg-x" id="pgDClose" aria-label="Close">✕</button>
  <div class="pg-thumb" id="pgDThumb"></div>
  <div class="pg-din">
    <div class="pg-meta" id="pgDMeta"></div>
    <h3 id="pgDTitle"></h3>
    <div class="pg-date" id="pgDDate"></div>
    <p id="pgDSum"></p>
    <a class="pg-btn" id="pgDGo" href="entry.html" data-label="Read">Read the full entry →</a>
  </div>
</aside>
"""
pages['unofficial'] = chrome('unofficial', 'The Playground — Vanessa Atta-Fynn',
    [('top', 'Featured'), ('collection', 'Explore'), ('contact', 'Contact')], u,
    'The Playground — experiments, essays, research notes and ideas by Vanessa Atta-Fynn.', pre=PG_PRE)

en = """
<section class="hero phero pg-ehero" id="top" data-s="0">
  <div class="hero-inner">
    <a href="unofficial.html" class="back rv" data-label="Playground">← The Playground</a>
    <div class="kicker rv" id="enKick"></div>
    <h1 class="display big2 rv" id="enTitle"></h1>
    <p class="lede rv" id="enSum"></p>
    <div class="en-meta rv" id="enMeta"></div>
  </div>
</section>

<section class="pg-entry" id="read" data-s="1">
  <div class="en-cover" id="enCover"></div>
  <div class="en-actions" id="enActions"></div>
  <article class="en-body" id="enBody"></article>
  <div class="en-more" id="enMoreWrap">
    <div class="kicker">More from the Playground</div>
    <div class="pg-grid three" id="enMore"></div>
  </div>
</section>
""" + CONTACT_SUB.format(n=2, idx='02') + """
<div class="en-exp" id="enExp" hidden><button type="button" class="pg-btn" id="enExpClose">✕ Close</button><iframe id="enExpFrame" title="Experience" allow="fullscreen; xr-spatial-tracking; autoplay"></iframe></div>
"""
pages['entry'] = chrome('entry', 'The Playground — Vanessa Atta-Fynn',
    [('top', 'Entry'), ('read', 'Read'), ('contact', 'Contact')], en,
    'An entry from The Playground by Vanessa Atta-Fynn.', pre=PG_PRE)

# ---------------- EDUCATION ----------------
import sys; sys.path.insert(0, '/tmp/v3d/src'); from edu_parts import MSC, BSC, CERTS
e = f'''
<section class="edu-page" id="top" data-s="0">
  <div class="edu-wrap">
    <div class="kicker rv">Education &amp; training</div>
    <h2 class="display" data-split>Where I <span class="serif">learned to learn.</span></h2>
    <div class="edu-tl">{MSC}{BSC}{CERTS}</div>
  </div>
</section>
''' + CONTACT_SUB.format(n=1, idx='01')
pages['education'] = chrome('education', 'Education — Vanessa Atta-Fynn',
    [('top', 'Education'), ('contact', 'Contact')],
    e, 'Education — MSc and BSc in Computer Science, University of Ghana, plus certifications and training.')

names = {'home': 'index.html', 'projects': 'projects.html', 'leadership': 'leadership.html', 'teaching': 'teaching.html', 'research': 'research.html', 'education': 'education.html', 'unofficial': 'unofficial.html', 'entry': 'entry.html'}
for k, html in pages.items():
    open(f'{D}/{names[k]}', 'w').write(html)
print('ok', {k: len(v) for k, v in pages.items()}, os.path.getsize(f'{D}/assets/app.js') // 1024, 'KB js')
