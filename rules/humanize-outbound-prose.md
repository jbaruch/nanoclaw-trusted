---
alwaysApply: false
applyTo: "** — when drafting an email or other prose the operator will send under their name, or a talk abstract he rewrites or publishes"
---

# Humanize Outbound Prose

## When It Applies

- Any email draft written for the operator: a new email, a reply, a forwarding note
- Other prose sent under the operator's name: a LinkedIn or Slack message, a comment, a cover note, an abstract
- A talk abstract or session description he rewrites or publishes, including another speaker's
- Not chat replies to the operator, status posts, or inbound-mail summaries

## Required Behavior

- Before writing, state the reader's question in one line from their full message; answer only that. Cut what fails "why does this reader need this?"; work facts count
- Before asking the reader for anything, check memory, the thread and earlier approvals
- Doubts, risks and compliance flags go in a card note, never the text
- "We" means a group the reader knows, never the operator plus the assistant
- Draft, then run `Skill(skill: "tessl__blog-writer")` on it as a humanization pass before posting to the chat
- Ask it to humanize the existing draft, keeping format, language, recipient and purpose
- Post only the humanized draft
- Names, dates, numbers, links, quotes and commitments stay as given; the pass changes wording, never content
- For an abstract or session description, run `Skill(skill: "tessl__cfp-abstract")` on it before the blog-writer pass, also for another speaker's talk: keep that speaker's facts and claims, no voice calibration
- Show one abstract text even with separate Summary and Description fields; split only when filling the form

## Missing Skill

- Exception for a container without `tessl__blog-writer` or `tessl__cfp-abstract`.
- Preconditions (all required):
  1. The `Skill()` call fails: skill not installed
  2. The posted draft carries one line naming the pass that did not run
- Every other draft runs its passes before posting
