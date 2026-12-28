// The approved case studies. Every number is checked; do not add, round or reword facts. img ids are in window.IMG.
const CASES = [
 {id: 'linkaja', name: 'LinkAja', kind: 'E-wallet', when: '2021 to 2023', role: 'Product Design Lead', reach: '70 million users',
  title: 'Customer service that costs up to 80% less.', line: 'An e-wallet with more than 70 million users learned to answer them itself.', hero: 'la-home',
  blocks: [
   {h: 'Every question went to a person', p: 'Security and account problems could only be fixed by an agent, so the cost of support grew with every new user. Thousands of old tickets were grouped by what people were trying to do. Then each kind got its own way out.', img: ['la-chat'], cap: 'One tap says what is wrong. If a person is needed, they arrive with the history already open.'},
   {h: 'About 72 of 100 cases now end in the app', p: 'The other 28 are the hard ones: disputes, signs of fraud, special cases. Those go to people on purpose. Over twelve months the cost of customer service went from an index of 100 to about 20.', img: []},
   {h: 'A home screen you can read at a glance', p: 'I co-led the redesign. One line of balance became three equal cards you can tap. White outlines on red became solid tiles. The payment prompt that stood in the way is gone. It is still the design in the app today.', img: ['la-before', 'la-home'], cap: 'Before, and the live app'},
   {h: '53 services, one set of icons', p: 'Glyphs in a single gradient became tiles coloured by family, so transport, bills and giving each have a colour of their own.', img: ['la-icons'], cap: 'All 53'}]},
 {id: 'komunal', name: 'Komunal', kind: 'Regulated fintech', when: '2024 to 2025', role: 'Senior Manager, Product Design and PM oversight', reach: 'Deposits with rural banks',
  title: 'The deposit that would not go through.', line: 'People got stuck at a bank limit. Now the app checks every route first, and 12 more in every 100 finish.', hero: 'ko-done',
  blocks: [
   {h: 'Locked in, then locked out', p: 'Checkout used to fix the amount and the payment method, then wait for money that a transfer limit could block. People were left with a deposit they could not pay for.', img: []},
   {h: 'Check first, lock later', p: 'For Rp750 million, three of the four routes stop at a limit and one gets through. The app now checks them all, recommends the one that works, and locks nothing until the money lands. Completion went from about 43% to about 55%.', img: ['ko-done'], cap: 'The shipped flow. The deposit starts the same day.', note: 'The lift is actual. Amounts on screen are illustrative.'},
   {h: 'Three departments, one sprint', p: 'In 17 months I moved Product, Engineering and Marketing onto one design system, one release platform and one two-week sprint. Web releases went from weeks to days, with compliance kept in step.', img: []}]},
 {id: 'dash', name: 'Dash and Lumio', kind: 'Restaurants and digital signs', when: '2016 to now', role: 'Founder and Director, VP of Design, now on both boards', reach: '200,000 customers a month',
  title: 'I founded a company, then learned to sit on its board.', line: 'Dash takes orders in restaurants. Lumio runs the screens you pass on the way there.', hero: 'lu-road',
  blocks: [
   {h: 'Table, kitchen, captain, back office', p: 'I founded Dash in 2016 and ran it for eight years. About 200,000 people a month order through it, in more than 30 restaurant chains.', img: []},
   {h: 'Screens in more than 150 places', p: 'I led design at Lumio in the same years. It tells the owners of digital signs what their screens are doing, and sells the time on them.', img: ['lu-road', 'lu-train', 'lu-market'], cap: 'Roads, trains and supermarkets in Jakarta'},
   {h: 'The other side of the table', p: 'Since 2021 I have been a commissioner of both companies. The work is strategy, risk, finance and governance, and speaking with investors.', img: []}]},
 {id: 'os', name: 'Restaurant OS', kind: 'Exploration with AI', when: '2026', role: 'Design and build', reach: 'Owner, guest and kitchen',
  title: 'The AI drafts it. A person says yes.', line: 'One restaurant on three screens, with an AI that proposes, shows why, and waits.', hero: 'os-live',
  blocks: [
   {h: 'The week is already drafted', p: 'On Monday morning the owner finds four things waiting for a yes. Every suggestion stands beside the records that back it, with one action and a way to say it is not useful.', img: ['os-plan', 'os-insight'], cap: 'Illustrative data'},
   {h: 'The same page, at dinner', p: 'At 19:40 on Christmas Eve it turns dark and shows only the evening.', img: ['os-live'], cap: 'Illustrative data'},
   {h: 'A kitchen screen for busy hands', p: 'The cook reads it from a step away. Taps only, with nothing to type and nothing to scroll. An allergy holds the order until the chef releases it.', img: ['os-pass', 'os-timing', 'os-allergy'], cap: 'Red is late or an allergy, amber is due soon, green is ready'},
   {h: 'A menu you can ask', p: 'Guests ask about a dish, and it answers from the recipe. When it is about an allergy, it sends them to the staff.', img: ['os-dish', 'os-ask'], cap: 'Photos: Joanie Simon and Alexey Demidov, Unsplash'}]},
 {id: 'station', name: 'Space station', kind: 'Exploration', when: '2026', role: 'Design and build', reach: 'A crew of seven',
  title: 'In a fire, the wall gives one order.', line: 'Screens for seven people a long way from help. They grew out of the kitchen screen, because both are read from a distance by people with busy hands.', hero: 'st-wall',
  blocks: [
   {h: 'You choose what the others see', p: 'The wall hangs where everyone eats, so it has to be useful without telling too much. Each reading has a switch, and the wall says so when someone shares nothing.', img: ['st-wall', 'st-share'], cap: 'The crew wall, and the captain’s own page'},
   {h: 'People first, then the fire', p: 'The first three seconds say one thing. Then one order, and who is still missing. Only when all seven are safe does one person go to fight it.', img: ['st-fire1', 'st-fire2', 'st-fire3', 'st-fire4'], cap: 'The same wall, from alarm to all clear'},
   {h: 'The ship suggests, the medic decides', p: 'Only the medic and the patient see this screen. There are three ways forward, each with one number.', img: ['st-medic'], cap: 'Amber means outside the usual range'},
   {h: 'Both ends read the same number', p: 'Whatever runs out first decides when to turn back.', img: ['st-suit', 'wrist'], cap: 'Inside the station, and on the arm of the suit', note: 'The people and readings are made up. Not tested in real use, and not medical advice.'}]},
 {id: 'home', name: 'Things at home', kind: 'Built with Claude Code', when: '2025 to now', role: 'Design, code and hardware', reach: 'One nightstand',
  title: 'The panel by my bed.', line: 'It reads my watch every 30 minutes and tells me what kind of day it is.', hero: 'ink-day',
  blocks: [
   {h: 'One look, no phone', p: 'A 7.5 inch e-ink panel shows readiness, sleep and today’s run. It is drawn in one bit, 800 by 480, and keeps working when the source is down.', img: ['ink-day', 'ink-night'], cap: 'Live since 2025, with no subscription to pay'},
   {h: 'A label for every pair of shoes', p: 'A small shelf label shows how far each pair has run and how much life is left, so I know when to retire them.', img: ['ink-shoe'], cap: '342 km, 457 to go'},
   {h: 'A watch app that reads like a cockpit', p: 'Dark glass, fine scales and one pointer that always means you, now. Colour appears only when something departs from normal.', img: ['ga-recovery', 'ga-training', 'ga-load'], cap: 'A concept, not affiliated with Garmin'}]},
 {id: 'agents', name: 'With AI agents', kind: 'Independent', when: '2025 to now', role: 'Product and AI design consultant', reach: 'From idea to software',
  title: 'Now I build them too.', line: 'I take products from an idea to working software with a team of AI agents, and coach designers who want to do the same.', hero: 'desk',
  blocks: [
   {h: 'An order desk that asks before it buys', p: 'Four scattered sources go in and are checked and cleaned. One decision comes out, with its confidence, for a person to approve.', img: ['desk'], cap: 'Illustrative data'},
   {h: 'A calendar that remembers your friends', p: 'Chrona reads your week and your circle’s, then drafts the plan. I owned the design system, the AI interaction and the prototype.', img: ['chrona'], cap: 'Chrona, built with Claude Code'}]},
 {id: 'early', name: 'Appsindo', kind: 'Apps for clients', when: '2011 to 2016', role: 'Lead UI/UX Designer', reach: 'Where it started',
  title: 'Queues, groceries, malls and cinemas.', line: 'Five years of client apps, from the first idea to delivery.', hero: 'ap-genki',
  blocks: [{h: 'Four of them', p: 'A queue for Genki Sushi, a self-service grocery for Foodhall, points from receipts for Summarecon Malls, and MATA2 for cinema tickets.', img: ['ap-genki', 'ap-foodhall', 'ap-mall', 'ap-mata'], cap: 'Appsindo Technology'}]}];
const ABOUT = {name: 'Denny Ryanto', what: 'Product designer in Jakarta', years: '15 years, since 2011', seek: 'I am looking for a Head or AVP of Product Design role in Jakarta.', study: 'B.A. in Graphic Design, Pelita Harapan University, 2004 to 2008', award: 'Customer Champion Award, LinkAja', certs: 'Three Anthropic certificates in AI fluency and AI-native development, 2026', aside: 'I used to pause films to stare at the screens in the background. Wondering who designs those is how I ended up designing real ones.', mail: 'denny.ryanto@gmail.com', mailto: 'mailto:denny.ryanto@gmail.com', linkedin: 'https://linkedin.com/in/denny-ryanto', cv: 'https://dennyryanto.github.io/denny-ryanto-resume.pdf'};
