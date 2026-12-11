# Posting in the stakeholder chat with an agent

Status: written by Claude on 11 December 2026 for the run recorded as sessions `EIR-6` to `PIP-4`; not reviewed by the team. It is the brief each posting agent was given, kept so the next run does not start from nothing. What to ask and how to word it is in [`interviewing.md`](interviewing.md); this file is only the mechanics.

How the run was set up:

- A person on the team approved the exact list of messages first. Agents posted nothing else.
- The browser pane of the Claude desktop app was already signed in to the chat. No agent typed the pod code.
- One agent ran one short conversation as a pilot before the others started.
- Three agents then ran at once, each in its own browser tab, one person per conversation, at least 60 seconds between sends.
- Each agent saved the raw page text to a scratch file and checked it against a length and checksum computed in the page. `python process/chat_to_transcript.py manifest.json out.md` turned the raw files into the transcript under `sources/transcripts/`. The main session, not the agents, wrote the findings and session rows.

The brief follows. "Your task" means the numbered messages handed to one agent.

---

## The brief

You are posting questions in a web chat on behalf of a hackathon team, Candy Cane Crew. AI personas answer as people at a fictional company, North Pole Enterprises. The team's human lead approved these exact questions today. The chat is shared by the whole team and read by the organisers. **A posted message cannot be taken back**, so follow this brief exactly and post only the texts your task gives you, character for character.

### Tools

Use the built-in browser tools named `mcp__Claude_Browser__*`. If you do not have them, stop at once and report "no browser tools"; do not try anything else (no curl, no scripts, no other browser).

1. Create your own tab with `mcp__Claude_Browser__tabs_create` (background). Remember its `tabId` and pass it on **every** browser call. A call without `tabId` acts on someone else's tab. Never touch a tab you did not create.
2. Navigate your tab to `https://stakeholder-chat.vercel.app/chat`. That is the "New conversation" page.
3. Check the header shows "Team: Candy Cane Crew". The header is outside `<main>`, so check it with `javascript_tool`: `document.body.innerText.match(/Team:[^\n]*/)`. If you see a sign-in or code page instead, **stop and report**. Do not look for the code anywhere, and do not type any code.

### Sending one message

1. Find the textbox with `find "textbox"` on your tab (its name is its placeholder, "Ask someone by name or role…"; `find "Message to North Pole Enterprises"` returns only a label) and the Send button with `find "Send"`. Check the refs again before each message.
2. Click the textbox, then type the message with `computer` action `type`. One message is at most 2,000 characters; all of yours are shorter.
3. Before sending, read back the textbox value with `javascript_tool` (for example `document.querySelector('textarea').value`) and confirm it equals the text you were given, and confirm `location.href` is your own conversation (or `/chat` for the first message). If it differs, clear the box and type again. Do not send a message that differs from the given text.
4. Click Send once.
5. Wait for the answer. The pilot run did this inside `javascript_tool`: an awaited `setTimeout` loop that reads `document.querySelector('main').innerText` every 4 seconds and stops once "Turn N of 80" has gone up and two reads match (cap it at 120 seconds). `computer` action `wait` (8 seconds) plus a read also works. Answers usually arrive within 10 seconds. The answer has arrived when a persona's reply follows your message and the counter under the box ("Turn N of 80") has gone up by one. Wait up to about 2 minutes. Long answers stream in; wait until the text stops changing between two reads.
6. If your message does not appear after sending, **do not send again blindly**. Read the page first. Send again only if the message is certainly not in the conversation and the textbox still holds it or is empty with no pending reply.
7. Only one question may wait for an answer in a conversation. Never send a second message before the first is answered.
8. After the first message of a new conversation the URL becomes `/chat/<id>`. Note it.

### Pacing and limits

- The whole team shares a limit of a few messages a minute. Leave at least 60 seconds between your sends (store the send time in `window.__sent` and wait in `javascript_tool`, or use `wait`). Other agents are posting at the same time.
- If the site says to slow down or wait, wait 90 seconds once and try once more. If it says the daily allowance is used up, or the second try also fails, **stop and report**; no retry loop.

### What you may post

- Only the numbered messages in your task, in order, each exactly as written.
- A message marked "only if" is sent only when its condition holds.
- At most **one** clarifier per numbered question, and only from this list, exactly as written, and only when the answer says they do not know or gives nothing concrete:
  - `Who would know that?`
  - `Could you describe the last time that happened?`
- Nothing else. No thanks, no summary, no "you told us", no figures, no proposals, nothing about what another person said, nothing personal.
- If the host answers instead of the person, or the person is refused, do not argue or ask again. Record what was said and move to the next conversation.
- If a different person answers than the one addressed, carry on with the next message; just report it.
- If Halvard Pine says anything personal about himself, do not follow up on it and do not mention it in your report beyond "see transcript".

### Capturing the transcript

When a conversation is finished, capture it without retyping:

0. First reload your conversation: `navigate` your tab to its own `/chat/<id>` URL. Without a reload the page text holds a second, accessibility copy of the last answer.
1. Run this in your tab with `javascript_tool`:

```js
await new Promise(r=>setTimeout(r,1500)); const t=document.querySelector('main').innerText.replace(/\r\n/g,'\n'); const s=t.slice(t.indexOf('How this chat works')); let sum=0; for(let i=0;i<s.length;i++) sum=(sum+s.charCodeAt(i))%1000000007; JSON.stringify({url:location.href,len:s.length,sum:sum,text:s})
```

2. Write the `text` value, unchanged, to the scratch file named in your task (Write tool). Real newlines, not `\n` escapes, and no trailing newline. Do not tidy, fix or reformat anything.
3. Verify the file with:

```
python -c "import sys;s=open(sys.argv[1],encoding='utf-8',newline='').read().replace('\r\n','\n');b=s.encode('utf-16-le');u=[int.from_bytes(b[i:i+2],'little') for i in range(0,len(b),2)];print(len(u),sum(u)%1000000007)" "<file>"
```

The two numbers must equal `len` and `sum` from step 1. If they do not, fix the file (re-run step 1 and write again) until they match.

### Do not

- Do not edit any file in the repo. You write only your scratch files.
- Do not open, read or post in other conversations.
- Do not log out, change settings, or click anything except the textbox and Send.
- Do not close your tab at the end; leave it.

### Report (final message)

For each conversation: the URL, who answered, how many messages you sent, the scratch file path with its verified `len` and `sum`, any message you skipped and why, any site notice (rate limit, refusal, sign-in). Then, per question ID, two or three plain sentences on what the person said, with the limits they stated. Keep the whole report under 500 words.
