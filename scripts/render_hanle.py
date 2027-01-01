#!/usr/bin/env python3
"""Render the independently maintained film page and companion article.
Run from the website repository: python scripts/render_hanle.py
The homepage and science links are maintained in their respective sources.
"""
import json
import re
from pathlib import Path
from render_pages import APEX_DIR, page_head, site_header, site_footer

BASE = "https://www.adventuressmalik.com"
WATCH = "/films/a-night-at-hanle-the-dark-sky/"
ARTICLE = "/articles/why-i-made-a-night-at-hanle/"
POSTER = "/assets/films/hanle-horizontal.webp"
VERTICAL = "/assets/films/hanle-vertical.webp"
VIDEO = "https://youtu.be/oLyamFkfNf0"
PLAYLIST = "https://www.youtube.com/playlist?list=PLeJ6N_BtsdPo"
EMBED = "https://www.youtube.com/embed/oLyamFkfNf0?rel=0"
TITLE = "A Night at Hanle: The Dark Sky"
DESC = "Watch the free documentary by Dr Satinder Singh Malik. A campfire in Hanle, Ladakh, opens a debate about empty space, relativity, the quantum vacuum and IME Cosmos."
ARTICLE_TITLE = "Why I Made A Night at Hanle: The Dark Sky"
ARTICLE_DESC = "From a fighter pilot’s question to an AI-assisted documentary: the director’s motivation, the science and philosophy behind the film, and how BlueMax Studios made it."
PERSON = {"@type":"Person", "name":"Dr Satinder Singh Malik", "url":BASE+"/", "@id":BASE+"/#person"}
ORG = {"@type":"Organization", "name":"BlueMax Studios", "url":"https://bluemaxstudios.com/"}
DATE = "2027-01-01"
PREFIX = "../../"

def breadcrumbs(label):
    return f'<nav class="breadcrumbs" aria-label="Breadcrumb"><a href="{PREFIX}index.html">Home</a> <span aria-hidden="true">/</span> <a href="{PREFIX}science/">Science &amp; IME Cosmos</a> <span aria-hidden="true">/</span> <span aria-current="page">{label}</span></nav>'

def head(title, description, path, schema, article=False):
    h = page_head(title+" | Dr Satinder Singh Malik", description, path, PREFIX,
        extra_head='<link rel="stylesheet" href="../../assets/css/hanle.css?v=20270101b">\n<meta name="robots" content="index,follow,max-image-preview:large">',
        schema_json=json.dumps(schema, ensure_ascii=False, indent=2))
    h = h.replace(BASE+"/assets/hero-malik-1240.webp", BASE+POSTER)
    h = h.replace('<meta name="twitter:card"', f'<meta property="og:image:alt" content="Official A Night at Hanle: The Dark Sky poster">\n<meta name="twitter:image" content="{BASE+POSTER}">\n<meta name="twitter:card"')
    if article:
        h = h.replace('property="og:type" content="website"', 'property="og:type" content="article"')
    else:
        h = h.replace('property="og:type" content="website"', 'property="og:type" content="video.movie"')
    return h

def header():
    # The press-kit pages are currently in English. Do not imply that they have a Hindi translation.
    h = site_header("", PREFIX)
    return re.sub(r' data-i18n="[^"]+"', "", "\n".join(line for line in h.splitlines() if 'id="lang-toggle"' not in line))+"\n"

def footer():
    f = re.sub(r' data-i18n="[^"]+"', "", site_footer(PREFIX))
    return f.replace("</body>", "<script>document.documentElement.lang='en';</script>\n</body>")

def write(path, content):
    p=APEX_DIR / path.strip("/") / "index.html"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")

video = {"@context":"https://schema.org","@type":"VideoObject","@id":BASE+WATCH+"#video",
    "name":TITLE, "description":DESC, "thumbnailUrl":["https://i.ytimg.com/vi/oLyamFkfNf0/hqdefault.jpg",BASE+POSTER],
    "uploadDate":"2027-01-01T08:00:29+05:30","duration":"PT47M38S","embedUrl":EMBED,
    "url":VIDEO,"inLanguage":"en","isAccessibleForFree":True,"creator":PERSON,"publisher":ORG,
    "mainEntityOfPage":BASE+WATCH}
watch_body=f"""
<main id="main-content">
  <div class="page-header">
    <div class="hanle-watch">
      {breadcrumbs("A Night at Hanle")}
      <p class="eyebrow">BlueMax Studios · A Cosmic Chatter · Episode 1</p>
      <h1>{TITLE}</h1>
      <p class="sec-lede">Is space really empty? Nine people, one campfire under the Ladakh sky, and a question that began in a fighter cockpit.</p>
      <div class="hanle-meta"><span>Feature documentary · India</span><span>Approx. 48 min</span><span>English with English subtitles</span><span>Released <time datetime="{DATE}">1 January 2027</time></span></div>
      <div class="hanle-player">
        <iframe src="{EMBED}" title="Watch A Night at Hanle: The Dark Sky, full documentary" width="1080" height="608" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
      </div>
      <div class="hanle-actions">
        <a class="btn btn-primary" href="{VIDEO}">Watch on YouTube →</a>
        <a class="btn btn-secondary" href="{PREFIX}{ARTICLE.strip('/')}/">Read the director’s story →</a>
      </div>
    </div>
  </div>
  <div class="hanle-watch">
    <div class="hanle-detail">
      <div class="hanle-reading">
        <h2>About the film</h2>
        <p>One August night at about 4,500 metres in Hanle, Ladakh, a former fighter pilot brings a question from his flying days to a gathering of friends: what is he actually flying through? An astronomer, experimentalist, flying companions, a Ladakhi engineer who became a lama, a Sanskrit scholar, a guide and a cook join the discussion.</p>
        <p>From the light of distant stars to Newton’s ideas about space, Einstein’s relativity, the Michelson–Morley experiment, quantum physics and the Indian philosophical concept of Ākāśa, the night becomes a debate about what we know, what we assume and what experiments could tell us.</p>
        <div class="hanle-note"><h2>Established science and an open proposal</h2><p>Relativity, gravitational waves, the Casimir effect and the results of the Michelson–Morley experiment belong to established physics. IME Cosmos, the director’s proposed medium with three levels and twelve-sided cells, is an independent, unconfirmed framework. The film proposes a measurement that could test it; it does not claim the theory has been experimentally validated.</p></div>
        <h2>Film credits and production</h2>
        <p>Written, directed and produced by <a href="{PREFIX}journey/">Dr Satinder Singh Malik</a>, former Indian Air Force fighter pilot, author and independent researcher. Production: <a href="https://bluemaxstudios.com/productions">BlueMax Studios</a>.</p>
        <p>The film uses fictional characters from Malik’s novels, synthetic voices and AI-generated or animated images alongside coded physics visualisations. The director appears in his own likeness with a synthetic voice. Historical sequences are identified as reconstructions; the telescope image of Webb’s First Deep Field is credited in the film. No observatory, university or named experiment has endorsed the documentary.</p>
        <h2>The trilogy: A Night at Hanle: A Cosmic Chatter</h2>
        <ol><li><strong>The Dark Sky</strong> — available to watch now.</li><li>The Hand on Every Atom — written; not yet released.</li><li>The Edge of Order — written; not yet released.</li></ol>
        <p>A Hindi version is in preparation. Follow the <a href="https://www.youtube.com/@ssmalik">official YouTube channel</a> for release updates.</p>
        <h2>Explore the ideas further</h2>
        <ul><li><a href="{PREFIX}{ARTICLE.strip('/')}/">Why I Made A Night at Hanle: The Dark Sky</a> — a companion article based on the director’s own production notes.</li><li><a href="{PREFIX}ime-cosmos/">IME Cosmos research portal</a> — the monograph, lectures and research ledger.</li><li><a href="https://www.iiap.res.in/outreach/hdsr/about/">Indian Institute of Astrophysics: Hanle Dark Sky Reserve</a> — independent background on the real location.</li><li><a href="https://www.ligo.caltech.edu/page/what-are-gw">LIGO: what are gravitational waves?</a> — established physics background.</li></ul>
        <p><strong>Join the discussion:</strong> <a href="{VIDEO}">Leave your questions and criticisms on the original YouTube film</a>.</p>
      </div>
      <aside class="hanle-aside">
        <img src="{PREFIX}{VERTICAL.lstrip('/')}" alt="Official vertical poster for A Night at Hanle: The Dark Sky" width="800" height="1422" loading="lazy">
        <p class="hanle-meta">Official film artwork · BlueMax Studios</p>
      </aside>
    </div>
  </div>
</main>
"""
write(WATCH,head(TITLE+" – Watch the Full Documentary",DESC,WATCH,video)+header()+watch_body+footer())

article_schema={"@context":"https://schema.org","@type":"Article","@id":BASE+ARTICLE+"#article",
  "headline":ARTICLE_TITLE,"description":ARTICLE_DESC,"image":[BASE+POSTER],"datePublished":DATE,
  "dateModified":DATE,"author":PERSON,"publisher":ORG,"mainEntityOfPage":BASE+ARTICLE,
  "inLanguage":"en","about":{"@type":"Movie","name":TITLE,"url":BASE+WATCH},"isAccessibleForFree":True}
article_body=f"""
<main id="main-content">
  <div class="page-header">
    <div class="hanle-watch">
      {breadcrumbs("The director’s story")}
      <p class="eyebrow">Film journal · Science, aviation &amp; philosophy</p>
      <h1>{ARTICLE_TITLE}</h1>
      <p class="sec-lede">From a question in the cockpit to a campfire at Hanle: what inspired the documentary, and how a one-person studio brought it to the screen.</p>
      <p class="hanle-meta">Dr Satinder Singh Malik · Based on the director’s presentation and production journal · <time datetime="{DATE}">1 January 2027</time></p>
    </div>
  </div>
  <article class="hanle-watch hanle-article hanle-reading">
    <figure><a href="{PREFIX}{WATCH.strip('/')}/"><img src="{PREFIX}{POSTER.lstrip('/')}" alt="A Night at Hanle: The Dark Sky official horizontal film poster" width="1600" height="900" fetchpriority="high"></a><figcaption>Official film poster, BlueMax Studios. <a href="{PREFIX}{WATCH.strip('/')}/">Watch the complete documentary free.</a></figcaption></figure>
    <h2>A question carried from the cockpit</h2>
    <blockquote>“I flew fighters, and at night I looked at a great deal of black sky. At school I was told that it was empty. This film is my long answer to that lesson.”</blockquote>
    <p>For Dr Satinder Singh Malik, the idea behind <em>{TITLE}</em> began long before the first frame was produced. During night flying, a familiar landscape could disappear beneath the dark, while the sky remained. What is the space through which an aircraft, a beam of light or a planet moves? The question eventually took form in the independent research project IME Cosmos.</p>
    <p>Rather than turn that question into another lecture, Malik wanted a conversation. A campfire provides a natural setting: friends from different disciplines bring distinct experiences, and their disagreements reveal what a single narrator might pass over. The nine people in the film come together in a fictional scene; most began as characters in the director’s novels <em>The Sovereign Code</em> and <em>Colours of Love</em>.</p>
    <h2>Why Hanle?</h2>
    <p>Hanle, high in Ladakh, is a place where the sky itself can become a subject of conversation. The real Hanle Dark Sky Reserve was designated in December 2022 and includes the area surrounding the Indian Astronomical Observatory. Its work connects astronomy, the protection of dark skies and local communities. <a href="https://www.iiap.res.in/outreach/hdsr/about/">The Indian Institute of Astrophysics describes the reserve and its purpose here.</a></p>
    <p>In the film, the camp is set at about 4,500 metres. An imagined gathering beneath those stars allows the story to move between what the eye can see and questions that cannot be resolved by looking alone. The documentary is not a location shoot or an official observatory production.</p>
    <h2>What is known, and what is proposed?</h2>
    <p>The conversation ranges across the history of thinking about space: Newton, the Michelson–Morley experiment, Einstein’s relativity and the quantum vacuum. General relativity describes gravity through spacetime geometry, and gravitational waves have been directly detected by LIGO. Modern quantum field theory distinguishes a vacuum state from a simple absence of everything. These are parts of existing physics, not evidence that any particular proposed medium exists.</p>
    <p>Indian philosophical discussions of Ākāśa provide another perspective on how humans have understood space. The film brings this tradition into the discussion as philosophy, not as an experimental substitute for physics. The director’s own <a href="{PREFIX}ime-cosmos/">IME Cosmos</a> framework proposes an underlying medium, organised into three levels and a twelve-sided cell geometry. These are unconfirmed proposals. The film’s experimentalist and astronomer challenge the ideas, and the story culminates in a proposed laboratory test. The important question is not whether the model can be illustrated convincingly; it is whether its predictions survive measurement.</p>
    <h2>Making a documentary without a camera crew</h2>
    <p>The production started from the voice track. The camp was built as a fixed 3D environment in Blender, with the position of every seat and character established before the shots were created. Still images were checked against approved character portraits, and nine synthetic voices were timed before the speaking shots were animated.</p>
    <p>Higgsfield, Google Veo and Flow, Runway and other generative tools helped create the camp, historical illustrations and scenery. ElevenLabs and Chatterbox supplied the voices. The production journal records 354 shots, 154 speeches and twenty numbered edit versions. When generated dialogue shots failed to preserve faces or seating arrangements, they were discarded and rebuilt from the planned set.</p>
    <p>For diagrams and visualisations of orbits, waves, fields and the proposed cell geometry, the director used Python and Blender, rather than asking an image generator to invent scientific illustrations. This distinction matters: code faithfully depicts the geometry and mathematical assumptions it is given, but a calculated illustration is not an experiment demonstrating that a hypothesis is true.</p>
    <p>The result is an AI-assisted film directed by one person. The director’s own likeness is used with his synthetic voice; the other camp characters are fictional. The silent historical reconstruction of Einstein’s 1920 Leiden lecture is labelled in the film. Webb’s First Deep Field is credited to NASA, ESA, CSA and STScI. The film has no institutional endorsement.</p>
    <h2>Beginning a trilogy</h2>
    <p><em>The Dark Sky</em> is the first of three planned documentaries under <em>A Night at Hanle: A Cosmic Chatter</em>. The scripts for <em>The Hand on Every Atom</em> and <em>The Edge of Order</em> are written. A Hindi version is in preparation. The first film is available free with English subtitles from 1 January 2027.</p>
    <p>The invitation is to watch, question, and disagree thoughtfully. An idea deserves questions, and science deserves evidence.</p>
    <div class="hanle-note"><h2>Watch the film</h2><p>Explore the full documentary and join the conversation.</p><div class="hanle-actions"><a class="btn btn-primary" href="{PREFIX}{WATCH.strip('/')}/">Watch the film →</a><a class="btn btn-secondary" href="{VIDEO}">Discuss on YouTube →</a></div></div>
    <h2>Sources and further reading</h2>
    <ul><li><a href="{PREFIX}ime-cosmos/">Dr Satinder Singh Malik: IME Cosmos research portal</a> (the independent proposal and its research programme).</li><li><a href="https://www.iiap.res.in/outreach/hdsr/about/">Indian Institute of Astrophysics: Hanle Dark Sky Reserve</a>.</li><li><a href="https://www.ligo.caltech.edu/page/what-are-gw">LIGO Laboratory: What are gravitational waves?</a></li><li><a href="https://science.nasa.gov/asset/webb/webbs-first-deep-field-nircam-image/">NASA: Webb’s First Deep Field (NIRCam Image)</a>.</li><li>Film-specific credits and making-of details: the director’s film presentation, biography and production journal (2026).</li></ul>
  </article>
</main>
"""
write(ARTICLE,head(ARTICLE_TITLE,ARTICLE_DESC,ARTICLE,article_schema,True)+header()+article_body+footer())
print("Rendered", WATCH, "and", ARTICLE)
