#!/usr/bin/env python3
"""Generates all dedicated internal pages for adventuressmalik.com."""
import json
from pathlib import Path
from render_pages import APEX_DIR, page_head, site_header, site_footer, breadcrumbs, venture_card_html


def write_subpage(folder: str, active: str, title: str, desc: str, eyebrow: str, h1: str, lede: str, main_html: str):
    out_dir = APEX_DIR / folder
    out_dir.mkdir(parents=True, exist_ok=True)
    bc = breadcrumbs([(h1, None)], "../")
    doc = f"""{page_head(f"{title} | Dr Satinder Singh Malik", desc, f"/{folder}/", "../")}
{site_header(active, "../")}
<main id="main-content">
  <div class="page-header">
    <div class="wrap-wide">
      {bc}
      <p class="eyebrow">{eyebrow}</p>
      <h1>{h1}</h1>
      <p class="sec-lede">{lede}</p>
    </div>
  </div>
  {main_html}
</main>
{site_footer("../")}"""
    (out_dir / "index.html").write_text(doc, encoding="utf-8")
    print(f"Rendered {folder}/index.html")


def main():
    ventures = json.loads((APEX_DIR / "content/ventures/ventures.json").read_text(encoding="utf-8"))

    write_subpage(
        "journey", "journey", "My Journey",
        "Biography of Dr Satinder Singh Malik — IAF Su-30 MKI fighter pilot, airline captain, mountaineer, researcher, author, and musician.",
        "Biography & Visual Journey", "Dr Satinder Singh Malik",
        "From Su-30 MKI cockpits and Himalayan ridges to scientific research, philosophy, and music.",
        """<section><div class="wrap-wide grid-2" style="align-items:start;">
  <div>
    <img src="../assets/about-general-1240.webp" alt="Dr Satinder Singh Malik" style="border-radius:var(--radius);box-shadow:var(--shadow-1);margin-bottom:1.25rem;" width="1240" height="531">
    <p>Commissioned into the Indian Air Force in 1997, Dr Satinder Singh Malik flew state-of-the-art Su-30 MKI fighters before transitioning to command commercial aircraft as an airline captain.</p>
    <p>Beyond aviation, he served as Director of the Air Force Directorate of Adventure and Director of the Indian Mountaineering Foundation, summiting Mt Kilimanjaro, Mt Elbrus, and Stok Kangri, and joining an Antarctic mountaineering expedition.</p>
    <p>Guided by his Gurus — Pilot Babaji and Mahavatar Babaji — his inquiry into consciousness, Vedic philosophy, and plenum physics spans twelve+ books and forty+ research papers.</p>
  </div>
  <div style="display:grid;gap:1rem;">
    <div class="card"><h3>1997 — Indian Air Force</h3><p>Commissioned as a fighter pilot; flew the Su-30 MKI multirole air superiority fighter.</p></div>
    <div class="card"><h3>Directorate of Adventure &amp; IMF</h3><p>Served as Director of the Air Force Directorate of Adventure and Director of the Indian Mountaineering Foundation.</p></div>
    <div class="card"><h3>Airline Captain</h3><p>Commands commercial airliners, carrying military precision into civil aviation.</p></div>
    <div class="card"><h3>Author, Researcher &amp; Musician</h3><p>Published books in English and Hindi, IME Cosmos research monograph &amp; papers, and original music on Spotify &amp; Apple Music.</p></div>
  </div>
</div></section>"""
    )

    write_subpage(
        "aviation", "aviation", "Aviation Portfolio",
        "Indian Air Force Su-30 MKI fighter pilot and commercial airline captaincy.",
        "Aviation", "Su-30 MKI Fighter Pilot to Airline Captain",
        "Over two decades in the cockpit — from supersonic air-superiority fighters to commercial airline command.",
        """<section><div class="wrap-wide">
  <div class="grid-2" style="margin-bottom:1.75rem;">
    <img src="../assets/aviation-1240.webp" alt="Dr Malik in IAF flight suit in front of a Su-30 MKI" style="border-radius:var(--radius);box-shadow:var(--shadow-1);" width="1240" height="531">
    <img src="../assets/aviation2-1240.webp" alt="Dr Malik in the cockpit" style="border-radius:var(--radius);box-shadow:var(--shadow-1);" width="1240" height="531" loading="lazy">
  </div>
  <div class="grid-2">
    <div class="card"><span class="badge">Indian Air Force</span><h3>Su-30 MKI Squadron Service</h3><p>Commissioned in 1997. Flew the Su-30 MKI and served as Director of the Air Force Directorate of Adventure.</p></div>
    <div class="card"><span class="badge">Commercial Aviation</span><h3>Airline Captain</h3><p>Commands commercial passenger aircraft, bringing discipline, precision, and calm under pressure.</p></div>
  </div>
  <div style="margin-top:1.5rem;">
    <a class="btn btn-primary btn-sm" href="../library/read/?slug=line-of-sight">Read Line of Sight (Illustrated Memoir) →</a>
  </div>
</div></section>"""
    )

    write_subpage(
        "adventures", "adventures", "Adventures & Mountaineering",
        "Kilimanjaro, Mt Elbrus, Stok Kangri, Antarctica, Mt Kailash, skydiving, and river rafting.",
        "Expeditions & Mountaineering", "Skies, Summits & Ice",
        "Summits across three continents, an Antarctic mountaineering expedition, and pilgrimage to Mt Kailash & Mansarovar.",
        """<section><div class="wrap-wide">
  <img src="../assets/adventure-page-1240.webp" alt="Mountaineers climbing a snow ridge at dawn" style="border-radius:var(--radius);box-shadow:var(--shadow-1);margin-bottom:1.75rem;width:100%;max-height:360px;object-fit:cover;" width="1240" height="531">
  <div class="grid-3" style="margin-bottom:1.75rem;">
    <div class="card"><span class="badge badge-gold">5,895 m</span><h3>Mt Kilimanjaro</h3><p>Tanzania · Africa's highest peak.</p></div>
    <div class="card"><span class="badge badge-gold">5,642 m</span><h3>Mt Elbrus</h3><p>Russia · Europe's highest peak.</p></div>
    <div class="card"><span class="badge badge-gold">6,153 m</span><h3>Stok Kangri</h3><p>Ladakh · Indian Himalaya.</p></div>
  </div>
  <div class="grid-2">
    <div class="card"><h3>Antarctica &amp; Kailash</h3><p>Antarctic mountaineering expedition and pilgrimage to Mt Kailash &amp; Mansarovar Lake in Tibet.</p></div>
    <div class="card"><h3>Aero &amp; Water Sports</h3><p>Experienced skydiver and whitewater river rafter; former Director, Indian Mountaineering Foundation.</p></div>
  </div>
  <div style="margin-top:1.5rem;">
    <a class="btn btn-primary btn-sm" href="../library/read/?slug=adventure-tourism-in-india">Read Adventure Tourism in India →</a>
  </div>
</div></section>"""
    )

    write_subpage(
        "philosophy", "philosophy", "Philosophy & Yoga",
        "Purushartha philosophy — Dharma, Artha, Kama, and Moksha — taught without dogma.",
        "Philosophy & Yoga", "Purushartha: Knowing Without Dogma",
        "True fulfilment is found at the intersection of Dharma, Artha, and Kama, which together lead to Moksha.",
        """<section><div class="wrap-wide">
  <div class="grid-4" style="margin-bottom:1.75rem;">
    <div class="card"><span class="badge deva">धर्म</span><h3>Dharma</h3><p>Righteousness, alignment with natural law, and ethical clarity.</p></div>
    <div class="card"><span class="badge deva">अर्थ</span><h3>Artha</h3><p>Purposeful prosperity, craftsmanship, and material stewardship.</p></div>
    <div class="card"><span class="badge deva">काम</span><h3>Kama</h3><p>Joy, aesthetic expression, love, and vital engagement with life.</p></div>
    <div class="card"><span class="badge deva">मोक्ष</span><h3>Moksha</h3><p>Liberation through direct knowing rather than blind belief.</p></div>
  </div>
  <div class="card">
    <h3>Related Books &amp; StorkLife</h3>
    <p>Explore <em>Beyond Common Sense</em>, <em>Knowing</em>, <em>A Logic of Every Being</em>, and <em>Science of Yoga</em> in the Open Library, or visit <a href="https://storklife.org" target="_blank" rel="noopener">StorkLife.org</a> for spiritual counselling.</p>
    <div style="display:flex;gap:.6rem;flex-wrap:wrap;margin-top:.5rem;">
      <a class="btn btn-primary btn-sm" href="../library/">Open Library</a>
      <a class="btn btn-secondary btn-sm" href="https://storklife.org" target="_blank" rel="noopener">Visit StorkLife.org</a>
    </div>
  </div>
</div></section>"""
    )

    write_subpage(
        "lectures", "lectures", "Lectures & Audiobooks",
        "Video lectures, talks, and ElevenReader audiobooks by Dr Satinder Singh Malik.",
        "Lectures & Audiobooks", "Talks, Expeditions & ElevenReader Audiobooks",
        "Listen to published audiobooks on ElevenReader alongside YouTube lectures and expedition films.",
        """<section><div class="wrap-wide">
  <div class="sec-head">
    <div>
      <p class="eyebrow">ElevenReader Audiobooks</p>
      <h2 class="sec-title">Published Audiobooks by Dr Satinder Singh Malik</h2>
    </div>
    <a class="btn btn-primary btn-sm" href="https://elevenreader.io/authors/satinder-singh-malik-audiobooks/2wmoa1O31QBUEZqiZcEj" target="_blank" rel="noopener">Full ElevenReader Author Catalog →</a>
  </div>
  <div class="grid-3" style="margin-bottom:2.5rem;">
    <a class="card" href="https://elevenreader.io/audiobooks/beyond-common-sense-audiobook/8Zgz05u5cUAUTMx7nLj8" target="_blank" rel="noopener" style="text-decoration:none;"><span class="badge">5h 53m</span><h3>Beyond Common Sense</h3><p>Listen on ElevenReader →</p></a>
    <a class="card" href="https://elevenreader.io/audiobooks/knowing-through-religion-and-philosophy-audiobook/Pxx3xkkFHB7ffvwxP2ZE" target="_blank" rel="noopener" style="text-decoration:none;"><span class="badge">6h 56m</span><h3>Knowing through Religion and Philosophy</h3><p>Listen on ElevenReader →</p></a>
    <a class="card" href="https://elevenreader.io/audiobooks/a-logic-of-every-being-audiobook/HekSiI0gpNHCwPl5Bl8e" target="_blank" rel="noopener" style="text-decoration:none;"><span class="badge">6h 7m</span><h3>A Logic of Every Being</h3><p>Listen on ElevenReader →</p></a>
    <a class="card" href="https://elevenreader.io/audiobooks/science-of-yoga-audiobook/DSEDNpOp4xh3NSW65Mwa" target="_blank" rel="noopener" style="text-decoration:none;"><span class="badge">3h 30m</span><h3>Science of Yoga</h3><p>Listen on ElevenReader →</p></a>
    <a class="card" href="https://elevenreader.io/audiobooks/ideal-constitution-of-a-just-state-audiobook/uQmrhnCJnVyN1fByQ5vs" target="_blank" rel="noopener" style="text-decoration:none;"><span class="badge badge-gold">Free · 4h 55m</span><h3>Ideal Constitution of a Just State</h3><p>Listen Free on ElevenReader →</p></a>
    <a class="card" href="https://elevenreader.io/audiobooks/the-real-constitution-of-bharat-audiobook/Goq8P3Q0i02ByaZSwUrM" target="_blank" rel="noopener" style="text-decoration:none;"><span class="badge">9h 35m</span><h3>The Real Constitution of Bharat</h3><p>Listen on ElevenReader →</p></a>
    <a class="card" href="https://elevenreader.io/audiobooks/line-of-sight-audiobook/r0O7QjCBSgz8YEmXjY9p" target="_blank" rel="noopener" style="text-decoration:none;"><span class="badge">7h 26m</span><h3>Line of Sight</h3><p>Listen on ElevenReader →</p></a>
    <a class="card" href="https://elevenreader.io/audiobooks/rediscovering-kosmos-and-the-laws-of-physics-audiobook/5YZczeRE2Kxo6FJD6dtl" target="_blank" rel="noopener" style="text-decoration:none;"><span class="badge">6h 15m</span><h3>Rediscovering Kosmos &amp; the Laws of Physics</h3><p>Listen on ElevenReader →</p></a>
    <a class="card" href="https://elevenreader.io/audiobooks/a-life-of-fulfilment-audiobook/DAk0ZeSlBh6bR70CDmkm" target="_blank" rel="noopener" style="text-decoration:none;"><span class="badge">6h 58m</span><h3>A Life of Fulfilment</h3><p>Listen on ElevenReader →</p></a>
    <a class="card" href="https://elevenreader.io/audiobooks/preparing-for-the-ssb-interview-audiobook/54iCV1z0tQfLXbMTPO4o" target="_blank" rel="noopener" style="text-decoration:none;"><span class="badge">7h 5m</span><h3>Preparing for the SSB Interview</h3><p>Listen on ElevenReader →</p></a>
    <a class="card" href="https://elevenreader.io/audiobooks/adventure-tourism-in-india-audiobook/dei0ZfMmFRk4GnAaxI3c" target="_blank" rel="noopener" style="text-decoration:none;"><span class="badge">5h 49m</span><h3>Adventure Tourism in India</h3><p>Listen on ElevenReader →</p></a>
    <a class="card" href="https://elevenreader.io/audiobooks/the-unbreakable-fitness-audiobook/eE4C8euU0kPilgeEKjba" target="_blank" rel="noopener" style="text-decoration:none;"><span class="badge">4h 13m</span><h3>The Unbreakable Fitness</h3><p>Listen on ElevenReader →</p></a>
    <a class="card" href="https://elevenreader.io/audiobooks/a-skyful-of-love-audiobook/wOJMT0kapCxOk8B9zguY" target="_blank" rel="noopener" style="text-decoration:none;"><span class="badge">1h 45m</span><h3>A Skyful of Love</h3><p>Listen on ElevenReader →</p></a>
    <a class="card" href="https://elevenreader.io/audiobooks/thank-you-for-existing-audiobook/OOchY2Mu3lUVMNOWbO9Z" target="_blank" rel="noopener" style="text-decoration:none;"><span class="badge">1h 38m</span><h3>Thank You for Existing</h3><p>Listen on ElevenReader →</p></a>
    <a class="card" href="https://elevenreader.io/audiobooks/colours-of-love-in-the-sky-audiobook/ej9v0EWioheVeO248JWO" target="_blank" rel="noopener" style="text-decoration:none;"><span class="badge">16h 22m</span><h3>Colours of Love in the Sky</h3><p>Listen on ElevenReader →</p></a>
    <a class="card" href="https://elevenreader.io/audiobooks/the-sovereign-code-book-i-the-termite-hill-audiobook/5QnaHItVNvsrzdhV4T2B" target="_blank" rel="noopener" style="text-decoration:none;"><span class="badge">19h 54m</span><h3>The Sovereign Code Book I: The Termite Hill</h3><p>Listen on ElevenReader →</p></a>
    <a class="card" href="https://elevenreader.io/audiobooks/the-sovereign-code-book-ii-antigravity-audiobook/t3875eGXR2lGYp8w6H1r" target="_blank" rel="noopener" style="text-decoration:none;"><span class="badge">20h 31m</span><h3>The Sovereign Code, Book II: Antigravity</h3><p>Listen on ElevenReader →</p></a>
  </div>
  <h2 class="sec-title" style="margin-bottom:1.2rem;">Documentaries, YouTube Talks &amp; Expeditions</h2>
  <div class="grid-3">
    <a class="card" href="../films/a-night-at-hanle-the-dark-sky/" style="text-decoration:none;"><img src="../assets/films/yt-ep1-en.jpg" alt="A Night at Hanle: The Dark Sky documentary thumbnail" style="border-radius:8px;aspect-ratio:16/9;object-fit:cover;" width="1280" height="720" loading="lazy"><span class="badge badge-gold" style="margin-top:.5rem;width:fit-content;">New Documentary · 48 min</span><h3>A Night at Hanle: The Dark Sky</h3><p>Watch Episode 1 free + series playlist →</p></a>
    <a class="card" href="https://youtu.be/u76tXZ2lGxo" target="_blank" rel="noopener" style="text-decoration:none;"><img src="../assets/video-1.jpg" alt="YouTube lecture thumbnail 1" style="border-radius:6px;" loading="lazy"><h3>Aviation &amp; Mindset</h3><p>Watch on YouTube →</p></a>
    <a class="card" href="https://youtu.be/xDezcB5c-NM" target="_blank" rel="noopener" style="text-decoration:none;"><img src="../assets/video-2.jpg" alt="YouTube lecture thumbnail 2" style="border-radius:6px;" loading="lazy"><h3>Flight Reflections</h3><p>Watch on YouTube →</p></a>
    <a class="card" href="https://youtu.be/LlocNZpyUoI" target="_blank" rel="noopener" style="text-decoration:none;"><img src="../assets/video-3.jpg" alt="YouTube lecture thumbnail 3" style="border-radius:6px;" loading="lazy"><h3>Cockpit &amp; Discipline</h3><p>Watch on YouTube →</p></a>
    <a class="card" href="https://youtu.be/QBRGJNAhfxs" target="_blank" rel="noopener" style="text-decoration:none;"><img src="../assets/video-4.jpg" alt="Expedition video 1" style="border-radius:6px;" loading="lazy"><h3>Mountain Expeditions</h3><p>Watch on YouTube →</p></a>
    <a class="card" href="https://youtu.be/uetiixVyhbc" target="_blank" rel="noopener" style="text-decoration:none;"><img src="../assets/video-5.jpg" alt="Expedition video 2" style="border-radius:6px;" loading="lazy"><h3>High-Altitude Courage</h3><p>Watch on YouTube →</p></a>
    <a class="card" href="https://youtu.be/CAJBUY3Y4VQ" target="_blank" rel="noopener" style="text-decoration:none;"><img src="../assets/video-6.jpg" alt="Expedition video 3" style="border-radius:6px;" loading="lazy"><h3>The Trail Ahead</h3><p>Watch on YouTube →</p></a>
  </div>
</div></section>"""
    )

    write_subpage(
        "music", "music", "Music & Poetry",
        "Original songs by Dr Satinder Singh Malik on Spotify, Apple Music, and YouTube.",
        "Music & Creative Work", "Original Songs & Verse",
        "Streaming on Spotify, Apple Music, and YouTube — alongside published English and Hindi poetry collections.",
        """<section><div class="wrap-wide">
  <img src="../assets/music.webp" alt="Dr Malik performing with an electric guitar" style="border-radius:var(--radius);box-shadow:var(--shadow-1);margin-bottom:1.5rem;width:100%;max-height:360px;object-fit:cover;" width="1700" height="729">
  <div style="display:flex;gap:.75rem;flex-wrap:wrap;margin-bottom:1.5rem;">
    <a class="btn btn-primary btn-sm" href="https://open.spotify.com/artist/2gb6LIbWjl6OdGxrbIaUmn" target="_blank" rel="noopener">Spotify</a>
    <a class="btn btn-secondary btn-sm" href="https://music.apple.com/us/artist/satinder-singh-malik/1795465164" target="_blank" rel="noopener">Apple Music</a>
    <a class="btn btn-secondary btn-sm" href="https://www.youtube.com/@ssmalik/releases" target="_blank" rel="noopener">YouTube Releases</a>
  </div>
  <div class="grid-3">
    <div class="card"><h3>Yellow Roses! Yellow Roses!</h3><p>Original Song · 4:23</p></div>
    <div class="card"><h3>I've Been Crazy and I've Been Bold</h3><p>The Pilot's Anthem · 4:05</p></div>
    <div class="card"><h3>Pole Pole, Slowly Slowly</h3><p>Climber's Song from Kilimanjaro · 5:14</p></div>
  </div>
</div></section>"""
    )

    ventures_cards = "\n".join(venture_card_html(v, "../") for v in ventures)
    write_subpage(
        "ventures", "ventures", "Ventures & Initiatives",
        "Ventures founded by Dr Satinder Singh Malik, including Maximus's Arthashastra, Stork Life, and BlueMax Studios.",
        "Ventures & Initiatives", "Ventures Founded by Dr Satinder Singh Malik",
        "Independent ventures spanning quantitative finance, spiritual counselling, film & creative production, aviation, cybersecurity, travel, civic tech, and fitness.",
        f'<section><div class="wrap-wide"><div class="ventures-grid">{ventures_cards}</div></div></section>'
    )

    write_subpage(
        "contact", "contact", "Contact",
        "Contact Dr Satinder Singh Malik for speaking, spiritual lectures, research, and publishing.",
        "Get in Touch", "Contact Dr Satinder Singh Malik",
        "Reach out for research inquiries, Stork Life spiritual counselling, or speaking engagements.",
        """<section><div class="wrap-wide grid-2">
  <div class="card">
    <h3>Direct Contact</h3>
    <p><strong>Email:</strong> <a href="mailto:admin@adventuressmalik.com">admin@adventuressmalik.com</a></p>
    <p><strong>Phone:</strong> <a href="tel:+919373043000">+91 93730 43000</a></p>
    <p><strong>Stork Life Lectures:</strong> <a href="https://storklife.org" target="_blank" rel="noopener">www.storklife.org</a></p>
  </div>
  <div class="card">
    <h3>Profiles &amp; Publications</h3>
    <p><a href="https://scholar.google.com/scholar?q=Satinder+Singh+Malik" target="_blank" rel="noopener">Google Scholar</a> · <a href="https://kuk.academia.edu/SatinderMalik" target="_blank" rel="noopener">Academia.edu</a></p>
    <p><a href="https://linkedin.com/in/adventuressmalik" target="_blank" rel="noopener">LinkedIn</a> · <a href="https://youtube.com/@ssmalik" target="_blank" rel="noopener">YouTube</a></p>
    <p><a href="https://open.spotify.com/artist/2gb6LIbWjl6OdGxrbIaUmn" target="_blank" rel="noopener">Spotify</a> · <a href="https://www.instagram.com/adventuressmalik/" target="_blank" rel="noopener">Instagram</a></p>
  </div>
</div></section>"""
    )

    write_subpage(
        "search", "", "Site Search",
        "Search books, research papers, ventures, and pages across adventuressmalik.com.",
        "Static Search", "Search Across the Website",
        "Instant client-side search across books, scientific papers, ventures, and pages in English and Hindi.",
        """<section><div class="wrap-wide">
  <div class="toolbar">
    <input id="site-q" class="input" type="search" placeholder="Search books, research papers, Hindi titles, or topics…" aria-label="Search website">
    <select id="site-type" class="select" aria-label="Filter by type">
      <option value="all">All Content</option>
      <option value="Book">Books</option>
      <option value="Research Paper">Research Papers</option>
      <option value="Venture">Ventures</option>
      <option value="Page">Pages</option>
    </select>
  </div>
  <p id="site-count" style="color:var(--text-dim);font-size:.88rem;margin:0 0 1rem;"></p>
  <div id="site-results" class="grid-2"></div>
</div></section>
<script>
(function(){
  var qEl=document.getElementById('site-q'), tEl=document.getElementById('site-type'),
      cEl=document.getElementById('site-count'), rEl=document.getElementById('site-results'), items=[];
  function esc(s){return String(s||'').replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
  function render(){
    var q=qEl.value.trim().toLowerCase(), t=tEl.value;
    var list=items.filter(function(x){
      if(t!=='all'&&x.type!==t)return false;
      if(q&&!(x.title+' '+x.subtitle+' '+x.description+' '+x.category).toLowerCase().includes(q))return false;
      return true;
    });
    cEl.textContent=list.length+' results';
    rEl.innerHTML=list.map(function(x){
      var href=x.url.startsWith('http')?x.url:'..'+x.url;
      var ext=x.url.startsWith('http')?' target="_blank" rel="noopener"':'';
      return '<article class="card"><span class="badge">'+esc(x.type)+'</span><h3><a href="'+esc(href)+'"'+ext+' style="text-decoration:none;color:inherit;">'+esc(x.title)+'</a></h3><p>'+esc(x.description)+'</p></article>';
    }).join('');
  }
  fetch('../public/search-index.json').then(function(r){return r.json();}).then(function(d){items=d;render();});
  qEl.addEventListener('input',render); tEl.addEventListener('change',render);
})();
</script>"""
    )


if __name__ == "__main__":
    main()
