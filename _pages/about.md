---
permalink: /
author_profile: true
classes: wide
redirect_from:
  - /about/
  - /about.html
---

{% include base_path %}

<div class="home-bio">
  <p>I am an Institute Professor and Professor of Computer Science and Data Science at NYU's Tandon School of Engineering and Center for Data Science, where I co-direct the <a href="https://vida.engineering.nyu.edu">VIDA Center</a>.</p>
  <p>My research develops methods and systems that help scientists, analysts, and domain experts obtain trustworthy insights from data. Working across data management, visualization, and AI/machine learning, my group tackles foundational computing problems motivated by applications in biomedicine, urban analytics, scientific reproducibility, and online wildlife crime.</p>
</div>

<section class="home-themes" aria-labelledby="research-themes-heading">
  <div class="home-section-header">
    <h2 id="research-themes-heading">Research Themes</h2>
    <div class="home-section-meta">
      <span>Click a theme to filter recent papers</span>
      <a href="{{ base_path }}/research/">Project overviews &rarr;</a>
    </div>
  </div>
  <div class="home-themes__grid">
    {% for theme in site.data.research_themes %}
    <div class="theme-card" role="button" tabindex="0" data-filter-theme="{{ theme.id }}" aria-pressed="false">
      <div class="theme-card__top">
        <span class="theme-pill" data-theme="{{ theme.id }}">{{ theme.tag }}</span>
        <a class="theme-card__link" href="{{ base_path }}{{ theme.url }}" title="Read more about {{ theme.tag }}">Overview &rarr;</a>
      </div>
      <p class="theme-card__summary">{{ theme.summary }}</p>
    </div>
    {% endfor %}
  </div>
</section>

<div class="home-parallel">
  <section class="home-panel" aria-labelledby="recent-papers-heading">
    <div class="home-section-header">
      <h2 id="recent-papers-heading">Recent Papers</h2>
      <div class="home-section-meta">
        <button type="button" class="theme-reset-btn" id="theme-filter-reset">All themes &times;</button>
        <a href="{{ base_path }}/publications/">All publications &rarr;</a>
      </div>
    </div>
    <div class="home-scroll">
      <ul class="home-paper-list" id="home-paper-list">
        {% assign featured_papers = site.publications | where: "featured", true %}
        {% for paper in featured_papers reversed %}
        <li class="home-paper" data-themes="{{ paper.themes | join: ' ' }}">
          {% if paper.image %}
          <a class="home-paper__thumb" href="{{ paper.paperurl | default: paper.url }}">
            <img src="{{ base_path }}{{ paper.image }}" alt="{{ paper.title }}" loading="lazy">
          </a>
          {% endif %}
          <div class="home-paper__body">
            <h3 class="home-paper__title"><a href="{{ paper.paperurl | default: paper.url }}">{{ paper.title }}</a></h3>
            <p class="home-paper__authors">{{ paper.authors }}</p>
            <p class="home-paper__venue">
              {% assign fallback_year = paper.date | date: "%Y" %}
              <em>{{ paper.short_venue | default: paper.venue }}</em>, {{ paper.year | default: fallback_year }}
              {% if paper.is_new %}<span class="paper-new-badge">NEW</span>{% endif %}
            </p>
            <div class="home-paper__footer">
              <span class="home-paper__links">
                {% if paper.paperurl %}<a href="{{ paper.paperurl }}">[Paper]</a>{% endif %}
                {% if paper.githuburl %}<a href="{{ paper.githuburl }}">[GitHub]</a>{% endif %}
                {% if paper.videourl %}<a href="{{ paper.videourl }}">[Video]</a>{% endif %}
                {% if paper.demourl %}<a href="{{ paper.demourl }}">[Demo]</a>{% endif %}
                {% if paper.docsurl %}<a href="{{ paper.docsurl }}">[Docs]</a>{% endif %}
                {% if paper.eventurl %}<a href="{{ paper.eventurl }}">[{{ paper.eventlabel | default: "Program" }}]</a>{% endif %}
                {% if paper.awardurl %}<a href="{{ paper.awardurl }}">[Award]</a>{% endif %}
              </span>
              {% for tid in paper.themes %}
                {% assign t_obj = site.data.research_themes | where: "id", tid | first %}
                {% if t_obj %}
                <button type="button" class="theme-pill theme-pill--sm" data-filter-theme="{{ t_obj.id }}" data-theme="{{ t_obj.id }}">{{ t_obj.tag }}</button>
                {% endif %}
              {% endfor %}
            </div>
          </div>
        </li>
        {% endfor %}
      </ul>
    </div>
  </section>

  <section class="home-panel" aria-labelledby="news-heading">
    <div class="home-section-header">
      <h2 id="news-heading">News</h2>
      <div class="home-section-meta">
        <a href="{{ base_path }}/talks/">Recent talks &rarr;</a>
      </div>
    </div>
    <div class="home-scroll">
      <ul class="home-news-list">
        <li class="home-news-item">
          Our article, "The Conception and Evolution of noWorkflow," appeared in <a href="https://doi.org/10.1016/j.is.2026.102830"><em>Information Systems</em></a>, synthesizing over a decade of research on transparently capturing, managing, and analyzing provenance from scripts (<a href="https://github.com/gems-uff/noworkflow">GitHub</a>).
        </li>
        <li class="home-news-item">
          I gave an invited talk at the <a href="https://cns-iu.github.io/workshops/2026-24hr/">24-Hour Human Physiology Event</a>, <em>"Streamlining Science, Streamlining Verification: Can We Trust an AI Agent That Explains Biology?"</em>, showing real examples of agent errors hidden behind fluent reports and why systematic verification is essential before trusting AI-generated scientific findings.
        </li>
        <li class="home-news-item">
          I participated in the International Seminar <em>"Artificial Intelligence in Education and Culture: Strategies for Thinking Futures,"</em> hosted by <a href="https://www.fundacaoitau.org.br/noticias/educacao/3-seminario-internacional-de-ia-debate-possibilidades-e-promove-reflexoes-sobre-futuros">Fundação Itaú</a>, discussing scientific rigor and lab-notebook-style provenance for AI workflows, investment in talent and representative data infrastructure, and critical inquiry in education.
        </li>
        <li class="home-news-item">
          I gave a keynote at the 1st Brazilian Scientific Diaspora Conference at Weill Cornell Medicine (co-organized by the Consulate General of Brazil in New York, PUB NY, and BALSA), <em>"Fazendo os dados falarem a mesma língua: IA e harmonização de dados nas ciências da vida"</em> (<em>Making data speak the same language: AI and data harmonization in the life sciences</em>).
        </li>
        <li class="home-news-item">
          At <a href="https://ieeevis.org/year/2026/program/content/579c3a5a-21e4-47ea-9ea1-48bf3fbf5e99/">IEEE VIS 2026</a>, Sonia Castelo and collaborators presented our paper, "UrbanTrace: LLM-Assisted Discovery and Semantics-Aware Integration of Spatial Data" (<a href="https://arxiv.org/abs/2607.25124">Paper</a> · <a href="https://github.com/VIDA-NYU/urbanTrace">GitHub</a>).
        </li>
        <li class="home-news-item">
          I am honored to have received the <a href="https://www.vldb.org/awards_women_in_DB.html">VLDB Women in Database Research Award</a>. I gave an invited talk and contributed an invited paper, "Semantic Data Systems: From Data Management to Data Understanding" (<a href="https://doi.org/10.14778/3827998.3838712">PVLDB 19(12), pp. 4973–4980</a>).
        </li>
        <li class="home-news-item">
          VIDA had a strong presence at <a href="https://vldb.org/2026/">VLDB 2026</a>:
          <ul>
            <li>Grace Fan, Eden Wu, and Majid Daliri presented "MosaicJoin: Compact Semantic Sketches for Value-Level Join Discovery" (<a href="https://doi.org/10.14778/3836663.3836722">PVLDB 19(11)</a>).</li>
            <li>Christos Koutras and collaborators presented a tutorial, "Interoperability in Healthcare: A Primer and New Frontiers" (<a href="https://doi.org/10.14778/3827998.3828149">PVLDB 19(12)</a>).</li>
            <li>I gave two workshop keynotes: "Semantic Data Systems: From Data Understanding to Agentic Workflows" (DashSys) and "Hammers for Biomedical Nails: From Matching to Meaning in Data Harmonization" (BioDMS).</li>
            <li>We presented three workshop papers: "AgentTrails: Towards Trust and Reuse for Agentic Tasks" (DashSys), "Quantizing Sampling-Based Inner Product Sketches" (VecDB), and "Data Gatherer Revisited: Scalable Dataset Reference Extraction from Biomedical Literature" (BioDMS).</li>
          </ul>
        </li>
        <li class="home-news-item">
          Our NSF-funded project combating wildlife trafficking in online marketplaces was featured in <a href="https://www.forbes.com/sites/melissacristinamarquez/2026/03/15/how-ai-is-tracking-illegal-wildlife-trade-hidden-in-online-marketplaces">Forbes</a>.
        </li>
        <li class="home-news-item">
          At <a href="https://2026.sigmod.org">SIGMOD 2026</a>, we presented demos of two open-source data harmonization tools:
          <ul>
            <li><a href="https://dl.acm.org/doi/10.1145/3788853.3801608">BDI-Kit Demo</a> (<a href="https://github.com/VIDA-NYU/bdi-kit">GitHub</a> · <a href="https://www.youtube.com/watch?v=AP0bF7nbLeQ">Video</a> · <a href="https://bdi-kit.readthedocs.io/">Docs</a>)</li>
            <li><a href="https://dl.acm.org/doi/10.1145/3788853.3801596">BDIViz in Action</a> (<a href="https://github.com/VIDA-NYU/bdi-viz">GitHub</a> · <a href="https://bdiviz.users.hsrn.nyu.edu/dashboard/">Live Demo</a>)</li>
          </ul>
        </li>
        <li class="home-news-item">
          Our paper on <strong>AutoDDG</strong> appeared at <a href="https://dl.acm.org/doi/10.1145/3786626">ACM SIGMOD 2026</a>. AutoDDG combines data profiling and LLMs to generate faithful textual descriptions of structured datasets (<a href="https://github.com/VIDA-NYU/AutoDDG">GitHub</a>).
        </li>
      </ul>
    </div>
  </section>
</div>

<script>
(function () {
  var activeTheme = null;
  var cards = document.querySelectorAll('.theme-card[data-filter-theme]');
  var tagBtns = document.querySelectorAll('.theme-pill--sm[data-filter-theme]');
  var papers = document.querySelectorAll('#home-paper-list .home-paper');
  var resetBtn = document.getElementById('theme-filter-reset');

  function applyFilter(themeId) {
    activeTheme = (activeTheme === themeId) ? null : themeId;
    cards.forEach(function (card) {
      var match = activeTheme && card.getAttribute('data-filter-theme') === activeTheme;
      card.classList.toggle('is-active', !!match);
      card.setAttribute('aria-pressed', match ? 'true' : 'false');
    });
    tagBtns.forEach(function (btn) {
      var match = activeTheme && btn.getAttribute('data-filter-theme') === activeTheme;
      btn.classList.toggle('is-active', !!match);
    });
    papers.forEach(function (item) {
      if (!activeTheme) {
        item.hidden = false;
      } else {
        var list = (item.getAttribute('data-themes') || '').split(/\s+/);
        item.hidden = list.indexOf(activeTheme) === -1;
      }
    });
    if (resetBtn) {
      if (activeTheme) {
        var activeCard = document.querySelector('.theme-card[data-filter-theme="' + activeTheme + '"] .theme-pill');
        var label = activeCard ? activeCard.textContent : activeTheme;
        resetBtn.innerHTML = 'Showing: ' + label + ' &times;';
        resetBtn.classList.add('is-visible');
      } else {
        resetBtn.classList.remove('is-visible');
      }
    }
  }

  cards.forEach(function (card) {
    card.addEventListener('click', function (e) {
      if (e.target && e.target.closest('a')) return;
      applyFilter(card.getAttribute('data-filter-theme'));
    });
    card.addEventListener('keydown', function (e) {
      if (e.key === 'Enter' || e.key === ' ') {
        if (e.target && e.target.closest('a')) return;
        e.preventDefault();
        applyFilter(card.getAttribute('data-filter-theme'));
      }
    });
  });

  tagBtns.forEach(function (btn) {
    btn.addEventListener('click', function () {
      applyFilter(btn.getAttribute('data-filter-theme'));
    });
  });

  if (resetBtn) {
    resetBtn.addEventListener('click', function () {
      applyFilter(activeTheme);
    });
  }
})();
</script>
