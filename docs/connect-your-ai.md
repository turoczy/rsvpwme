# Connect your AI

You can connect an AI assistant like Claude or ChatGPT to RSVP w/ me, then just ask it things. "What's happening in Portland this weekend?" "Find me a free meetup next week."

It connects through what's called an MCP server, a standard way for AI apps to plug into other services. Ours lives at `https://rsvpw.me/mcp`. You don't need an API key or a password. When you connect, an rsvpw.me page opens. Sign in there with Google and click **Allow**.

**Setup steps for each app** (Claude, ChatGPT, Claude Code, Gemini CLI) are on the [front page of this repo](../README.md). Your Settings page also has the address and a copy button: Settings → Integrations → **Connect your AI**.

Look for the **Pro tip** cards on the River, event pages and My events. Until you've connected an AI, the card has a short message you can copy and paste into it to get set up, plus a button to connect. Once you're connected, it first offers a message that installs the RSVP w/ me skill, then a different question to ask your AI each time you visit. Click **Copy** to grab just the text in the box. On an event page it includes the event's name and link. Close any card with ×.

## What it can do

**Free:** connecting is free. Your AI can search events, look up an event and browse the tags. It can also find events like one you name (`get_similar_events`): events that share a tag, the same venue, or the same week, soonest first. It can read these help pages too (`get_help`), so you can ask it how something on RSVP w/ me works. It can also answer **Still going?** for you the day before something you're going to (Still going or Can't make it), but only on a connection made after this was added, and only if the Allow page listed it. Older connections can't answer it. Disconnect and reconnect the app to allow it. Can't make it takes Going off and keeps the Like. The question closes when the event's day arrives. If you've already taken Going off, your AI's Still going answer says "You're not going to this one anymore." and changes nothing.

We tell your AI that Going means you plan to be there. If you're not sure you'll make it, it suggests a Like instead.

Searches follow your **IRL only** switch on the River: with it on, online events are left out and your AI is told so. Ask for "online events" or "in person only" in a chat to change that for one question, and the switch stays as it is.

**Paid:** it can also see your plans and friends, and Like events for you. That means:

- Events you've Liked or are Going to, and your past events
- Who you follow (people and tags)
- Which friends are going, for any dates you name ("Is my friend Stephen going to anything on Friday?"). It sees only what each friend lets you see. See [Who sees my Likes and Going](profile-and-privacy.md#who-sees-my-likes-and-going).
- Which friends you most often say you're Going to the same events with
- Your Inbox: invites, follow requests, notifications, introductions from friends who think you should meet someone, your **Still going?** questions, and drop-out alerts (it can read them, not send them)
- Similar events, ranked the way the event page ranks them, with why each one is there and which friends are going (same rule: only what each friend lets you see)
- Like and un-Like events for you. The Allow page says so when the app asks for it. We tell your AI to Like only when you ask.

It can't change anything else, except what you turn on under [Friend groups and invites](#friend-groups-and-invites-paid).

On a free account, if you ask for something that needs the paid plan, your AI gets a short note saying so and keeps helping with search. The note has your own link to the paid plan (a one-time price, no subscription). It works for 30 minutes and goes straight to checkout, with no sign-in. When you've paid, the page says you're all set. If your AI still says "paid plan," start a new chat.

## Friend groups and invites (paid)

Your AI can manage your [friend groups](inviting.md#friend-groups-paid) and invite friends to events for you. Two things you allow separately on the Allow page, both off unless you check them:

- **Manage your friend groups**
- **Let your AI send event invites to your friends**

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

On a free account, your AI tells you these are part of the paid plan.

## Things to ask

Ask the way you'd ask a friend. A few to start with:

**Anyone (free):**

- "What's happening in Portland this weekend?"
- "Find me a free meetup next week."
- "What's the most popular event this week?"
- "Any AI or startup events in Seattle next month?"
- "What kinds of events can you search for?"
- "Tell me about this event: https://rsvpw.me/events/…" (paste any event link)
- "Show me more events like this one." (with an event link)

**Paid:**

- "What am I up to this weekend?"
- "What did I Like that's coming up?"
- "Are any of my friends going to something this week?"
- "Is my friend Stephen going to anything on Friday?"
- "Two things Thursday night. Which one has more of my friends going?" (close friends count first)
- "Who do I go to events with most?"
- "What kinds of events do I usually go to?"
- "Find me upcoming events like the ones I usually go to."
- "Anything in my Inbox I need to answer?"
- "Who am I following?"
- "Like the first two." (after a search, so it knows which ones)
- "What friend groups do I have?"
- "Make a group called Startup with Ana and Ben."
- "Invite my Tech group to Demo Night."

## The Allow page

When you connect, you see what the app is asking for, and where you'll be sent after. If you don't recognize that address, don't allow this. Some apps say **Unverified app**. That means RSVP w/ me hasn't checked who made it.

Click **Deny** and nothing is shared.

## How many apps

- **Free:** keep 2 AI apps connected at once, and connect up to 2 new ones an hour and 3 a day. Reconnecting an app you already have doesn't count. Connecting a third disconnects one, and the Allow page tells you which.
- **Paid:** keep up to 25 connected at once.

## When you connect a new app

We email you. The subject starts "A new app", for example "A new app can see your RSVP w/ me account". If that wasn't you, the email has a link to disconnect it. You get it again if an app you already connected is allowed to do more, like answering **Still going?**.

The Allow page lists what the app will be able to do, including answering **Still going?** for you when that's part of the access.

## Seeing and disconnecting

Settings → Integrations → **Connect your AI** lists every connection: its name, what it can do, when it was created and last used. Click **Revoke** to disconnect one, and it stops working, even if your AI app refreshed its sign-in after you opened the page. Your AI app can also disconnect itself. If a connection was already gone (say, you revoked it in another tab), you'll see "Already disconnected." There's also a list of recent agent activity: what your AI changed (like a Like) and any time it hit a limit. When an answer didn't change anything, it reads "<app> answered Still going for <event>, but nothing changed". Activity older than 30 days is deleted.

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
