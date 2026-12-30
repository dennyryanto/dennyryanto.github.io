const IMG = /*IMG*/{};
const CASES = [
 {id:'linkaja', name:'LinkAja', num:'−80%', what:'customer-service cost', role:'Product Design Lead', yr:'2021 to 2023', draw:'linkaja', h:'Design that cut OPEX 80% for 70 million users.',
  sub:'Security and account issues could only be fixed by an agent, so support cost grew with every new user. Self-service flows and intent routing broke that link.',
  stats:[['−80%','customer-service cost'],['70M+','users reached by the new home screen'],['~72%','support cases solved in the app']]},
 {id:'komunal', name:'Komunal', num:'+12 pts', what:'deposit funnel', role:'Senior Manager, Product Design', yr:'2024 to 2025', draw:'komunal', h:'Transformed how a regulated fintech designs, plans and ships.',
  sub:'In 17 months I moved Product, Engineering and Marketing onto one design system, one release platform and one sprint, and used that footing to lift deposit-funnel completion by about 12 points.',
  stats:[['+12 pts','deposit-funnel completion'],['1 system','shared by three organisations'],['1 sprint','for three departments']]},
 {id:'board', name:'Dash and Lumio', num:'~200K', what:'customers a month', role:'Founder, now Commissioner', yr:'2016 to present', draw:'dash', h:'<span class="nb">Board-level</span> judgment, <span class="nb">design-level</span> craft.',
  sub:'I founded and ran a B2B product company for eight years, and have sat on its board since 2021.',
  stats:[['~200K','Dash customers a month'],['30+','restaurant chains'],['150+','Lumio locations']]},
 {id:'ai', name:'Independent', num:'0→1', what:'AI-native builds', role:'Product and AI design consultant', yr:'2025 to present', draw:'independent', h:'Making design teams <span class="nb">AI-native.</span>',
  sub:'A data-to-decision workflow that puts live, AI-driven decisions in front of the people running a business, and Chrona, an AI-first social-planning app built with multi-agent Claude Code.',
  stats:[['0→1','prototypes with Claude Code'],['3','Anthropic certificates'],['MCP','agentic workflows']]}];
const LAB = [
 {name:'Restaurant OS', h:'A restaurant OS that drafts the decisions and leaves them to people.', img:'pass', alt:'The kitchen screen on a steel wall, with order tickets'},
 {name:'Space station', h:'A space station where the crew chooses what the wall shows.', img:'wall', alt:'The crew wall in the galley of a space station'},
 {name:'Built with AI', h:'Shipping real products with AI, end to end.', draw:'eink', alt:'Line drawing of an e-ink panel in three layers'},
 {name:'AI-assisted UI', h:'What if Garmin Connect read like a cockpit?', draw:'cockpit', alt:'Line drawing of a phone app in three layers'}];
const HEAD = 'Design leadership, measured in outcomes.';
const INTRO = 'I lead product design and the transformations that make it stick, across fintech, enterprise and consumer platforms.';
const CLIENTS = ['LinkAja','Komunal','Dash','Lumio'];
const MAIL = 'mailto:denny.ryanto@gmail.com', CV = 'https://dennyryanto.github.io/denny-ryanto-resume.pdf', LI = 'https://linkedin.com/in/denny-ryanto';
const TALK = 'Open to a Head or AVP of Product Design mandate where design owns outcomes, building and scaling teams, design systems and AI-native practice.';
const links = () => `<a href="#work">Work</a><a href="#lab">Lab</a><a href="#contact">Contact</a><a href="${CV}">Resume</a>`;
const draw = (s, alt) => `<canvas class="draw" data-stack="${s}" data-clear role="img" aria-label="${alt || 'Line drawing of the product in three layers'}"></canvas>`;
const stats = c => `<ul class="stats">${c.stats.map(([n, t]) => `<li><b>${n}</b><span>${t}</span></li>`).join('')}</ul>`;
const media = l => l.img ? `<img src="${IMG[l.img]}" alt="${l.alt}">` : draw(l.draw, l.alt);
const btn = (c, t) => `<button class="open" aria-expanded="false" data-open="${c.id}"><span class="t0">${t || 'Read the case study'}</span><span class="t1" hidden>Close</span></button>`;
const more = (c, html) => `<div class="more" id="m-${c.id}"><div>${html}</div></div>`;
const cta = () => `<p class="cta"><a href="${MAIL}">Get in touch</a><a href="${LI}">LinkedIn</a><a href="${CV}">Resume (PDF)</a></p>`;
