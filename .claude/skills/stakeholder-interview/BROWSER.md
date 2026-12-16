# Driving the stakeholder chat

Mechanics for steps 2 and 4 of [SKILL.md](SKILL.md). They worked on 10–13 December 2026. If the page has changed, check before relying on them.

## Tab and sign-in
- Use the built-in browser. Open your **own tab** (`tabs_create`, then `navigate` to `https://stakeholder-chat.vercel.app/chat`). A person may be using the front tab, and their clicks would move yours.
- Check that the header shows Candy Cane Crew and Challenge F. If it asks for the pod code, ask the user to type it. Never type or store the code.
- `/chat` opens a **new conversation**. Post only into conversations you opened. To continue one of yours, reopen it from the sidebar and check its turn count first.

## Sidebar sync
List the conversations with `javascript_tool`:

```js
[...document.querySelectorAll('aside a[href^="/chat/"]')].map(a=>a.getAttribute('href')+' | '+a.innerText.replace(/\n/g,' '))
```

Titles are the shortened opening message, so several can share one. Tell them apart by time, message count and who actually answered.

## Sending
- Find the message box with `find` ("Ask someone by name" or "Message to North Pole Enterprises") and click it by `ref`, never by coordinates: the layout shifts as replies arrive.
- Type, press Return, wait about 12 seconds. Two independent questions fit in one `browser_batch`.
- Read the latest replies and the turn counter:

```js
const t=document.querySelector('main').innerText; const p=t.split('Candy Cane Crew:'); location.pathname+'\n'+p.slice(-2).map(s=>s.split('answered.')[0]).join('\n=====\n')+(t.match(/Turn \d+ of 80/)||[''])[0]
```

Check the pathname is still your conversation. "Turn N of 80" is the answer count.

## Limits and failure states
- The limits (message length, one waiting question, per-minute and daily allowance, turn 80, closing date) are in the field guide at the end of `docs/organisers/welcome.md`.
- A failed send shows a state instead of a reply:
  - Retry once: `rate_limited` (wait a minute), `busy`.
  - Stop and tell the user: `budget`, `stopped`, `oversize`, `conversation_limit`, `unauthenticated`.
- If the line drops, read the conversation before pressing "Ask again", so nothing is sent twice.
- The site is not reachable from a cloud container. Run on the user's machine.

## Verbatim capture
Dump the whole conversation in Q/A form before leaving it:

```js
const t=document.querySelector('main').innerText; const b=t.slice(t.indexOf('Candy Cane Crew:'), t.lastIndexOf('Message to North Pole')); b.split('Candy Cane Crew:').slice(1).map((s,i)=>{const x=s.split(/\n\d\d:\d\d\n(?:[A-Z]{2,3})\n/); return `**Q${i+1}:** ${x[0].trim()}\n\n> ${(x[1]||'').split(/\n\n\d\d:\d\d\n/)[0].trim()}\n`}).join('\n')
```

Copy the words unchanged. Add only layout, the conversation URL and the times.
