# Connect your AI

You can connect an AI assistant like Claude or ChatGPT to RSVP w/ me, then just ask it things. "What's happening in Portland this weekend?" "Find me a free meetup next week."

It connects through what's called an MCP server, a standard way for AI apps to plug into other services. Ours lives at `https://rsvpw.me/mcp`. You don't need an API key or a password. When you connect, an rsvpw.me page opens. Sign in there with Google and click **Allow**.

**Not sure how to set it up?** Point your AI at `rsvpw.me/mcp` (or just `rsvpw.me`) and ask it to read the page. It gets plain next steps for signing up or connecting, in text. Once it's connected, it can check what it's allowed to do the same way. If you open that address in a browser, nothing looks different.

**Setup steps for each app** (Claude, ChatGPT, Claude Code, Gemini CLI) are on the [front page of this repo](../README.md). Your Settings page also has the address and a copy button: Settings → Integrations → **Connect your AI**.

Look for the **Pro tip** cards on the River, event pages and My events. Until you've connected an AI, the card has a short message you can copy and paste into it to get set up, plus a button to connect. Once you're connected, it first offers a message that installs the RSVP w/ me skill, then a different question to ask your AI each time you visit. Click **Copy** to grab just the text in the box. On an event page it includes the event's name and link. Close any card with ×.

## What it can do

**Whatever is free on the website is free from your AI.** Connecting is free, and a free account's AI can do what you can do on a free account. It can:

- Search events, look up an event and browse the tags. It can also find events like one you name (`get_similar_events`): events that share a tag, the same venue, or the same week, soonest first.
- Read these help pages (`get_help`), so you can ask it how something on RSVP w/ me works.
- See what you see: events you've Liked or are Going to, your past events, who you follow (people and every tag, custom ones too, with friends you've muted marked muted), which friends are going for any dates you name ("Is my friend Stephen going to anything on Friday?"), and your Inbox (invites, follow requests, notifications, introductions, your **Still going?** questions, and drop-out alerts). That includes everyone who made an account from your invite link and how they answered. When several made accounts together, your AI sees the list of who they are, up to 50 people from one burst, plus a count of how many it didn't list. The Inbox page lists everyone. A name that looks like a web address shows as "Someone" there too. Holidays you've Liked show up in your plans, marked as holidays. They're dates to note, never counted as plans. It sees only what each friend lets you see. See [Who sees my Likes and Going](profile-and-privacy.md#who-sees-my-likes-and-going).
- Read your settings: who sees you, who sees your Likes and Going, the weekly email, IRL only and whether your city shows.
- Give you your [invite link](inviting.md#your-invite-link). Ask "What's my invite link?" It asks if you'd like people to be able to follow you on RSVP w/ me. Say yes and you get your invite link. Say no and you get the plain site link. Or just say which one you want, for the site or for an event, and it skips the question. An event link that lets people follow you has your invite link in it, like [Let them follow me](inviting.md#inviting-friends-to-an-event) on the website, but the link doesn't show whether you're going. If the event is cancelled or over, you get the plain event link. An Anonymous account gets no event link that lets people follow it. If you don't have an invite link yet, or yours is paused, expired, or on hold while we take a look, it says so and gives you no link that lets people follow you. If yours has hit its joins for the day, you still get it, and it says nobody can join with it until after midnight Pacific. It can't make a new invite link, pause it, or reset it. Do that under **Invite your friends** on My events.
- Like and un-Like events for you, and answer **Still going?** for you the day before something you're going to (Still going or Can't make it). The Allow page says so when the app asks for it, and you have to say yes. Older connections can't do this. Disconnect and reconnect the app to allow it. Can't make it takes Going off and keeps the Like. The question closes when the event's day arrives.

The small notes your AI can add to an event that mention you or your friends are on the paid plan. A free account's AI gets the event itself.

We tell your AI that Going means you plan to be there. If you're not sure you'll make it, it suggests a Like instead.

Searches follow your **IRL only** switch on the River: with it on, online events are left out and your AI is told so. Ask for "online events" or "in person only" in a chat to change that for one question, and the switch stays as it is.

**Changes it can make, if you allow them.** The Allow page (and the question your AI asks when it signs you up from a terminal, below) has one line for these, off unless you say yes: **Answer invites, mark you Going, approve follow requests, and change who can see you and your settings. It should confirm with you in the chat first.** That last part is what we ask your AI to do; we can't check it from our side. With it, your AI can:

- Answer an invite from a friend: I'm in (which also marks you Going), Maybe, or Can't.
- Mark you Going to an event, or take Going off. We tell your AI to do it only when you ask.
- Approve or decline a follow request. A declined person isn't told. "Approve all" is only there when the website offers it, and your AI shows you exactly who it would approve before it does anything. With this line on, your AI sees who is asking but not their bio.
- Change your settings, the same ones as your Settings page. The weekly email and IRL only change right away. Anything that changes who sees what (who sees you, who sees your Likes or Going, whether your city shows) is a preview first: your AI is told to show you what would change and wait for your yes. A Public profile and Close friends as an audience are on the paid plan, so a free account's AI can't turn them on.

**Muting friends, if you allow it.** The Allow page has its own line for this, off unless you say yes: **Mute and unmute your friends. They won't know.** With it, your AI can mute or unmute one of your friends, the same as **Mute** on the website (see [Muting someone](friends-and-following.md#muting-someone)), and it can see which friends you've muted when it reads your settings. It works only on your friends, named by their handle or their name. We tell your AI to do it only when you ask. Connections made before this existed don't have it. Disconnect and reconnect the app to allow it.

**Following tags, if you allow it.** The Allow page has its own line for this too, off unless you say yes: **Follow and unfollow tags for you.** With it, your AI can follow or unfollow a tag, the same as **Follow #tag** on the website (see [Following tags](friends-and-following.md#following-tags-paid)), and it can see which tags you follow. The website's rules apply: following a new tag is part of a paid account, so on a free account your AI gets a short note with the upgrade link instead, and nothing changes. Unfollowing always works. We tell your AI to do it only when you ask. Connections made before this existed don't have it. Disconnect and reconnect the app to allow it.

**Following people, if you allow it.** The Allow page has its own line for this too, off unless you say yes: **Follow people for you.** With it, your AI can follow or unfollow someone by their @handle, the same as **Follow** on their profile (see [Following someone](friends-and-following.md#following-someone)). The website's rules apply: someone who approves follows gets a request, and a free account can follow up to 3 people, so past that your AI gets a short note with the upgrade link and nothing changes. Your AI can follow at most 5 people a day, 20 a week and 50 a month; follows you make on the website don't count, and unfollowing always works. We tell your AI to do it only when you ask. Connections made before this existed don't have it. Disconnect and reconnect the app to allow it.

It can't change anything you haven't allowed: not your account, and not anything beyond the lines above and what you turn on under [Friend groups and invites](#friend-groups-and-invites-paid). Inviting friends to an event is free too, with the same daily limits as the website, if you allow it on the Allow page. It's told to show you who it will invite and wait for your yes.

**Paid:** it can also see which friends you most often say you're Going to the same events with, manage your friend groups, and get similar events ranked the way the event page ranks them, with why each one is there and which friends are going (same rule: only what each friend lets you see).

On a free account, if you ask for something that needs the paid plan, your AI gets a short note saying so and keeps helping with everything else. The note has your own link to the paid plan (a one-time price, no subscription). It works for 30 minutes and goes straight to checkout, with no sign-in. When you've paid, the page says you're all set. If your AI still says "paid plan," start a new chat.

## Friend groups and invites (paid)

Your AI can manage your [friend groups](inviting.md#friend-groups-paid) and invite friends to events for you. Two things you allow separately on the Allow page, both off unless you check them:

- **Manage your friend groups**
- **Let your AI send event invites to your friends. It should confirm with you in the chat first.**

Connections made before these existed don't have them. Disconnect and reconnect the app to turn them on.

**What it can do:**

- `list_friend_groups` shows your groups and who's in them.
- `get_group_suggestions` shows the groups the site would suggest.
- `create_friend_group`, `rename_friend_group` and `delete_friend_group` do what they say.
- `add_friend_to_group` and `remove_friend_from_group` change who's in a group.
- `invite_friends` invites friends, or whole groups, to an event.

Listing groups and suggestions only needs a paid account. The rest need the matching checkbox. Close friends can be listed and invited, but you change it by starring or unstarring friends.

**Naming a friend:** your AI can use a friend's handle or their name. If two of your friends share a name, it asks you which one.

**How inviting works:** nothing is sent right away.

1. Your AI shows you who it will invite, who it skips and why (already Going, already invited), and how many invites you have left today.
2. It asks you. Nothing is sent until you say yes.
3. That preview is good for 10 minutes. After that, it makes a new one.

The daily limits are the same as the website, and shared with it. See [Limits](inviting.md#limits). Your friends can't tell an AI sent the invite. It reads "(your name) invited you," like any other.

On a free account, your AI tells you the friend group tools are part of the paid plan. Inviting friends to an event works on a free account too, if you allowed it.

## Things to ask

Ask the way you'd ask a friend. A few to start with:

**Free:**

- "What's happening in Portland this weekend?"
- "Find me a free meetup next week."
- "What's the most popular event this week?"
- "Any AI or startup events in Seattle next month?"
- "What kinds of events can you search for?"
- "Tell me about this event: https://rsvpw.me/events/…" (paste any event link)
- "Show me more events like this one." (with an event link)
- "What am I up to this weekend?"
- "What did I Like that's coming up?"
- "Are any of my friends going to something this week?"
- "Is my friend Stephen going to anything on Friday?"
- "Two things Thursday night. Which one has more of my friends going?" (close friends count first)
- "What kinds of events do I usually go to?"
- "Anything in my Inbox I need to answer?"
- "Who am I following?"
- "Like the first two." (after a search, so it knows which ones)
- "Who can see my Likes?"
- "What's my invite link?"
- "Give me a link to Demo Night that lets people follow me."
- "Give me a link to RSVP w/ me that doesn't let people follow me."

**Free, if you allowed changes:**

- "Say I'm in for Ana's invite."
- "Mark me Going to Demo Night."
- "Approve the follow request from Ben."
- "Turn off my weekly email."
- "Mute Ben." (if you allowed muting)
- "Follow the #python tag." (if you allowed following tags; following a new tag is paid)
- "Follow @ben." (if you allowed following people)

**Paid:**

- "Who do I go to events with most?"
- "Find me upcoming events like the ones I usually go to."
- "What friend groups do I have?"
- "Make a group called Startup with Ana and Ben."
- "Invite my Tech group to Demo Night."

## No browser? Sign up or sign in from your terminal

**Claude Code** connects without a key. Your AI runs `claude mcp add --transport http rsvpwme https://rsvpw.me/mcp` (after removing an old rsvpwme entry, if there is one). Then you restart Claude Code, type `/mcp`, pick rsvpwme and sign in with Google. That also makes your account if you're new. Nothing secret ends up in your shell history.

If you use another AI that runs in a terminal, you don't need to open a browser at all. Tell it "Sign me up for RSVP w/ me" or "Connect my RSVP w/ me." It works the same whether you already have an account or not.

1. Your AI says hello with the RSVP w/ me mark first, before anything else (a one-line mark in a narrow terminal; teal and magenta, if your terminal does color). Then it asks for the email on your Google account. Use that email: it's how you'll sign in on the website later.
2. We email you. Usually it's a code: the subject contains **RSVP w/ me code**, and the code is in the body, never in the subject. It's 6 digits, works once, and expires in 15 minutes. If we can't send a code, the email is "Sign in to RSVP w/ me" or "About your RSVP w/ me request" (see below). If your AI can read your email, it fetches the code itself. It checks every 30 seconds for up to 5 minutes, so it may say "waiting on the email." If it can't read your email, it asks you to find the message (check spam) and read it the code.
3. **Got a friend's invite link?** Give it to your AI (the one that starts with `rsvpw.me/f/`) and once the code checks out, it tells you who sent it (their name in quotes, then their @handle if they have one). It asks you about the invite last, after the other questions, and your AI can't finish setting you up until you answer. See [If a friend invited you](#if-a-friend-invited-you) below.
4. Your AI asks a few questions, one at a time. If you're new: the name you want shown, how visible you want to be (Anonymous, Private or Public), whether you want the weekly email, and whether to show your city. Skip a question and you get the website's defaults: Private, weekly email on, city hidden. Public is on the paid plan, so a free account that picks it is saved as Private and your AI gets your upgrade link. Everyone is then asked what your AI may do, all in one question: Like events, answer invites and change settings, send invites to friends, mute friends, follow and unfollow tags, follow people, and manage friend groups (paid plan only). Each one is still off unless you name it; a plain "yes" gets you asked which ones. What you pick waits for your OK, unless you choose to [stay in the terminal](#stay-in-the-terminal). See [Your AI starts read only](#your-ai-starts-read-only). If you already have an account, you're only asked that last part. Your privacy settings aren't touched.
5. You get a key, shown once. The key starts read only, unless you picked [terminal only](#stay-in-the-terminal). With your OK, your AI puts the address (`https://rsvpw.me/mcp`) and the header `Authorization: Bearer <key>` into your app's own MCP settings. It never puts the key in a command line, where your shell history would keep it, and never saves it to a file. If you're new, you get a quick welcome: a one-line burst with "Welcome to RSVP w/ me" and "You're in, (your name)." Then your AI offers to look at what's coming up this week, and only looks if you say yes. If you already had an account, it's one line, a welcome back, and your AI checks your Inbox so you can see it work. Your AI also tells you what works now and what's waiting for your OK.

A new account is free, like any other. If you made your account only from a terminal, you add Google later by signing in with Google at the same address. The key shows up in Settings → Integrations → **Connect your AI** as **Terminal** with the date. You can keep up to 5 personal keys. If you already have 5, your AI tells you to remove one in Settings first.

**If the email says to sign in with Google first:** your account's last Google sign-in is more than 90 days old. Sign in with Google on rsvpw.me once, then ask your AI to try again. If the email says "We couldn't do this for this address," your AI can't connect that address. Questions? [support@rsvpw.me](mailto:support@rsvpw.me).

### If a friend invited you

If a friend sent you their invite link, give it to your AI when you sign up. Your AI has to send it along with the code from your email. Either way you get an answer: your AI asks you one question in our words, or it tells you the link isn't working. It will always ask you about a friend's invite before finishing, and it never answers for you. If the link isn't working, nothing is sent. Your answer does what it would on the website:

- **New account:** yes sends that friend a follow request. If they'd already approved you, you follow them right away.
- **Account you already have:** you're offered the ordinary **Follow**.
- **New account:** your AI tells you "(Your friend) will see that you made an account from their link, whatever you answer."
- **Anonymous account:** your AI tells you "You're anonymous. Following shows your name to (your friend)," and "To stay hidden, say no." If you're new and pick Anonymous, your AI tells you "You're anonymous. (Your friend) sees your name only — no @handle, photo or bio — whatever you answer." The Anonymous choice itself says "Only mutual friends, and people you follow or ask to follow, see your name."
- **Free account:** your AI tells you the follow counts toward the 3 people you can follow.
- **No:** no follow request goes out. Your friend still sees that you made an account from their link.

If you said yes and the request couldn't go out (the invite isn't available anymore, the link is taking a breather, a limit), your AI tells you in one line.

If the link doesn't work anymore, you aren't asked anything and nothing changes.

### Your AI starts read only

Unless you pick [terminal only](#stay-in-the-terminal), an AI that signs in from a terminal can only look at first. It can see your events, plans, friends, Inbox, and invite link, and nothing more. Anything else it asked for waits for your OK: Like events, answer invites, mark you Going, approve follow requests, change your settings, send invites, mute friends, follow tags and people, and manage friend groups (paid plan).

We email you with the subject "Your AI is waiting for your OK." It lists what the AI asked for and has a link. The link works for 48 hours.

- **Approve** needs a Google sign-in as that account, within the last few minutes. That's how we know it's you and not your AI. Tick what you're OK with and tap **Approve**.
- **Decline** doesn't need a sign-in. Your AI stays read only.
- You can also answer from the notice in your Inbox, or from Settings → Integrations → **Connect your AI**, where it says **Waiting for your OK**.

Not you? Decline, then click **Revoke** on the connection called Terminal in Settings.

**Skip the question for the things you trust.** In Settings → Integrations → **Connect your AI** there's a section called **When an AI signs in from a terminal**. Each thing your AI can ask for has a box: **Allow without asking me**. Tick a box and an AI that signs in from a terminal gets that ability right away. We still email you to say what it got. Turning a box on needs a recent Google sign-in. Turning one off doesn't.

### Stay in the terminal

If you're signing up from a terminal, or you made your account in one and have never signed in with Google, you get one more choice after you pick what your AI may do. If you picked nothing, you aren't asked:

1. **Wait for my OK by email (recommended).** What you picked waits until you approve it, as above.
2. **Terminal only: start now.** Your AI can do what you picked right away, on your word. No Google sign-in.

Your AI has to ask you. If you don't clearly pick 2, it waits.

Pick terminal only and we email you "Your AI can now act on your RSVP w/ me account." It lists what your AI can do and has a **Remove this AI** link. You don't need to sign in to use it, and it works for as long as that AI is connected. There's a notice in your Inbox too. Removing an AI ends its access right away. Your plans and Likes stay. If your invite link works, the page adds "Your invite link still works. To turn off the old one, get a fresh link on My events."

It covers that one AI. The next one that signs in from a terminal asks you again. If your account has ever signed in with Google, you won't see this choice, since you can approve with Google. Accounts made before we last restored our data don't see it either. If it can't be done, your AI says terminal only isn't available for this account, and what you picked waits for your OK.

### If you didn't ask for a code

Someone typed your address, or you got an email that says "Someone asked to connect an AI to your RSVP w/ me account from a terminal." Don't use the code, and nothing changes. The code does nothing unless it's entered. A new account isn't made from a code that's never used.

### When an AI connects to your existing account from a terminal

We tell you two ways:

- An email with the subject "An AI was connected to your RSVP w/ me account from a terminal." It says someone connected to your account with "an AI app, from a terminal," and what it can see: events, the ones you're Going to or Liked, who you follow, which friends are going, your Inbox, and your invite link. If that AI asked for more, you get "Your AI is waiting for your OK" instead, or "Your AI can now act on your RSVP w/ me account" if you picked terminal only (see above).
- A notice in your Inbox: "An AI was connected from a terminal on (date). Not you?" with a **Remove** button.

If that wasn't you, tap **Remove** on the notice, or go to Settings → Integrations → **Connect your AI** and click **Revoke** on the connection called Terminal. The key stops working right away. A brand new account doesn't get this alert, since nobody had an account to tell, unless you picked [terminal only](#stay-in-the-terminal).

If an account was made from a terminal and you then sign in with Google for the first time, we send the same email and Inbox notice for each AI key on that account that still works, so you can remove any you don't know about.

## The Allow page

When you connect, you see what the app is asking for, and where you'll be sent after. If you don't recognize that address, don't allow this. Some apps say **Unverified app**. That means RSVP w/ me hasn't checked who made it.

Click **Deny** and nothing is shared.

## How many apps

- **Free:** keep 2 AI apps connected at once, and connect up to 2 new ones an hour and 3 a day. Reconnecting an app you already have doesn't count. Connecting a third disconnects one, and the Allow page tells you which.
- **Paid:** keep up to 25 connected at once.
- **Keys from a terminal:** these are personal keys. You can have up to 5 at once, on any account.

## Daily limit

Your AI can make up to 4,000 calls a day. When it checks its own connection, that doesn't count.

## When you connect a new app

We email you. The subject starts "A new app", for example "A new app can see your RSVP w/ me account". If that wasn't you, the email has a link to disconnect it. You get it again if an app you already connected is allowed to do more, like answering **Still going?**.

The Allow page lists what the app will be able to see, including "Your invite link," and what it will be able to do, including answering **Still going?** for you when that's part of the access.

## Seeing and disconnecting

Settings → Integrations → **Connect your AI** lists every connection: its name, what it can do, when it was created and last used. Click **Revoke** to disconnect one, and it stops working, even if your AI app refreshed its sign-in after you opened the page. Your AI app can also disconnect itself. If a connection was already gone (say, you revoked it in another tab), you'll see "Already disconnected." Disconnecting an AI doesn't turn off your invite link. If yours works, you see "Your invite link still works. To turn off the old one, get a fresh link on My events." after "Connection revoked." There's also a list of recent agent activity: what your AI changed (like a Like) and any time it hit a limit. When an answer didn't change anything, it reads "<app> answered Still going for <event>, but nothing changed". Activity older than 30 days is deleted.

Paid accounts can also make up to 5 **tokens for other apps** in the same spot.

## Known errors

### Hermes: "OAuth flow expired. Return to Hermes and try again."

You see this in your browser after you sign in and click **Allow**, when you connect from [Hermes Agent](https://hermes-agent.nousresearch.com/).

This page comes from Hermes, not RSVP w/ me. Hermes stopped waiting before your sign-in got back to it. Nothing was connected and nothing was shared.

To fix it:

1. Close the error page.
2. In a new terminal window (not inside a running Hermes chat), run:
   ```
   hermes mcp login <name>
   ```
   `<name>` is what you called RSVP w/ me in your Hermes config. This waits up to 5 minutes for you. Adding the server from inside a chat only gives you about 30 seconds, which usually isn't enough.
3. When the rsvpw.me page opens, sign in with Google and click **Allow** within those 5 minutes.
4. If Hermes runs on a different computer than your browser (a server, or another machine on your network), follow Hermes's guide to [OAuth over SSH and remote hosts](https://hermes-agent.nousresearch.com/docs/guides/oauth-over-ssh) first. The sign-in has to get back to the computer Hermes is waiting on.
5. To check that it worked, go to Settings → Integrations → **Connect your AI**. Hermes shows up in the list once it's connected.

On a free account, each try that gets as far as **Allow** counts toward connecting 2 new apps an hour, so if it keeps failing, wait an hour before you try again. Still stuck? Email [support@rsvpw.me](mailto:support@rsvpw.me) with the time you tried.

## Send an event to your AI

On any event, click **Invite**, then **Send to my agent**. It copies the event so you can paste it to your AI.

## Want it to know RSVP w/ me better?

There's a skill file that teaches your AI how to use RSVP w/ me well. It's in this repo too. The [front page](../README.md) says how to add it.
