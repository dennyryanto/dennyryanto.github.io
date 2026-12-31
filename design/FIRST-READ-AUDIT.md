# First-read audit

A prompt for checking whether a page makes sense to someone who has never heard of the project.
Paste everything under the line into a new session, and fill in the first two lines. A new session matters: one that helped write the page already knows what it means.

---

Audit these pages: [ALL PAGES, or list them]
The reader: [a hiring manager or recruiter for a Head of Product Design role. They know design. They do not know my projects, my clients' products, banking in Indonesia, or the names I use for things.]

Check whether that reader understands each page the first time, without help. This is about meaning, not style, grammar or visual design. Report only. Do not change anything until I say yes.

**1. Read it cold**
- Open the page as a visitor sees it, at phone width (390) and desktop width (1440). Read only what is on the screen, top to bottom, including labels, captions and buttons. Count text inside a product screenshot only when the page depends on it. Skip the menu, the footer and decoration.
- Open every tab, switch and picker once, because some text only shows after a tap.
- Do not open the source, notes, handoff documents or git history yet. If you already know the project, use a fresh agent that gets only the page's text and screenshots.
- After the first screen (on the phone, before scrolling), stop and write down what you think this is, who it is for and what it does. Do the same after the opening paragraph and its list. These are your real first impressions, so do not correct them later.

**2. Answer five questions, using only the page**
1. What is this?
2. Who is it for, and what problem do they have?
3. What does it do about it?
4. What did Denny do, and what did others or AI do?
5. Is it live, a concept or client work, and is there anything that runs?

Mark each one: clear on the first screen, clear later (say where), or never clear.

**3. Go through every line**
Flag a line when one of these is true:
- **Unexplained word:** a term, product name, unit or acronym the reader has not met yet. Check the order: a word explained further down still counts.
- **Rule before reason:** it states a design rule, a number or a decision before the reader knows the thing it applies to.
- **Inside talk:** it makes sense only to someone who was in the project, such as a name for a part, a reference to an earlier version or a file, or an answer to a question the reader never saw.
- **No subject:** you cannot tell what "it", "this" or "the bar" refers to.
- **Picture without a point:** the caption does not say what to look at or why it matters.
- **Looks like a mistake:** two things seem to disagree or repeat, such as one item shown with different numbers.
- **Empty claim:** you could put the same sentence on any other project.

For each flag, ask "so what?" as the reader would. If the page has no answer, that is the finding. Keep the ten that hurt most on each page.

**4. Check against the facts**
Now read the facts: `design/AUDIT.md`, the resume at the root, the page's own source in `design/next/pages/`, and the project's repository if it has one. Say which you used. For each fix, find the fact that supports it. If the fact is not there, do not make one up. Put the question under "I need from you".

**5. Report**
Start with one table for all pages: page, the five answers (clear, later or never), number of flags, and a verdict of clear, needs work or start over. Put the worst page first.

Then for each page:
- What you thought it was after the first screen, in one sentence, and whether that was right.
- The flags, worst first: where it is, the line as written, what a first-time reader would think, and a rewrite.
- What to move, cut or add, if the order is the problem.
- What already works and should stay.

End with "I need from you": the questions only I can answer.

**Rules for the rewrites**
- Say what it is, then who it helps, then how it works, then the design detail.
- Explain a term in the same sentence where it first appears, in everyday words. Keep a professional term only if the reader needs it later.
- Plain, full, short sentences. No exclamation marks, em dashes or filler.
- Keep a page about the same length. If a term needs explaining, cut something less useful to make room.
- Do not add numbers, results or claims that are not already on the site or confirmed by me.
- Never call a concept a product or an app that exists.
- Follow `CLAUDE.md` and `design/AUDIT.md` for the names and facts that have already been decided.
- Do not flag something only to have a finding. If a page is clear, say so in one line.
