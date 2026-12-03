# Conduit Patches (`v1.26.0`)

Total patches: **170** — Discord Android `355.10 - Stable` (`355010`).

| Patch | Default | Description |
| --- | --- | --- |
| `Account & server creation dates` | On | Shows exact creation dates and ages decoded from Discord Snowflakes on user profiles and server menus. |
| `Account switcher` | Off | Switch between multiple Discord accounts from the You tab, your profile bar or Settings. |
| `Alert when you're removed` | Off | Get a heads-up when a friend unfriends you, or a server kicks or bans you. Based on RemovedConnectionAlerts by iyu46. |
| `Always expand profile bios` | Off | Removes line clamping on user profile bios so full About Me text is readable without tapping View Full Bio. |
| `Always open links externally` | Off | Opens all web links directly in your default browser instead of Discord's in-app browser. |
| `Always trust links and files` | Off | Opens links and files without Discord's "Are you sure?" warnings. Based on AlwaysTrust by zt and Trwy. |
| `Animation speed & smoothness` | On | Make Discord's UI transitions instant, snappy (0.5x), balanced (0.75x), or silky smooth (1.25x) across sheets, drawers, and lists. |
| `Anonymous file names` | Off | Files you send get a random name instead of the one on your phone. Based on Anonymous File Names by k1ng_op. |
| `Auto-mute / deafen on voice join` | Off | Automatically mute your mic or deafen when joining a voice channel without fighting manual unmuting. |
| `Auto-mute new servers` | On | Automatically mutes and suppresses @everyone/@here/role pings on newly joined servers without touching existing ones. |
| `Auto-spoiler media uploads` | Off | Automatically marks outgoing photos, videos, or all file uploads as spoilers across all chats, servers, or NSFW channels. |
| `Banners in Do Not Disturb` | Off | New messages still pop up at the top while you're on Do Not Disturb, without a sound. |
| `Conduit button on profile bar` | On | A shortcut to Bettercord settings, next to the notifications bell. |
| `Conduit settings` | On | Adds Bettercord to Discord's settings, where you turn each feature on or off, in your language. Needed by every feature. |
| `Bring back Tenor GIFs` | On | Tenor GIFs show in Discord's GIF picker again, mixed with Discord's own or on their own. Inspired by BringBackTenor by Livie. |
| `Browse & save server emojis` | On | Adds Browse emojis & stickers to any server hold menu with search, CDN link copy, and gallery download. |
| `Bulk delete messages` | Off | Select multiple messages and delete them all at once, in one chat or across channels, servers and DMs. |
| `Bypass NSFW and spoiler gates` | Off | Auto-reveals blurred spoilers and bypasses client-side NSFW channel and sensitive media gates. |
| `Bypass client slowmode lock` | Off | Unlocks the message composer during slowmode and auto-queues early messages to send the instant slowmode ends. |
| `Call connect & join vibration` | Off | Crisp haptic pulse when a voice call connects, disconnects, or when someone joins your empty voice channel. |
| `Chat & channel exporter` | Off | Export cached messages from any channel or DM to a clean TXT or HTML transcript directly from the channel hold menu. |
| `Clean channel names` | Off | Removes emoji and symbols from channel names, and can show spaces instead of dashes. |
| `Clean chat input buttons` | Off | Individually hide the Gift Nitro, Apps/Commands, or Voice Message buttons from the message composer bar. |
| `Clean tracking links` | On | Strips tracking parameters like utm_*, fbclid, igsh and YouTube/Spotify si tokens when sending, copying or opening links. |
| `Clean username display` | On | Hide noisy server tags, clan badges, and decorative username flair across chat rows and user profiles. |
| `Clone emojis and stickers` | Off | Tap a custom emoji or sticker in chat to add it to one of your servers. Based on ExpressionCloner by Ven. |
| `Complete Quests automatically` | Off | Account risk: Finishes video, Play and Activity Quests in the background using desktop heartbeats. Discord may pause Quests or restrict accounts. |
| `Complete badges automatically` | Off | Account risk: Sends simulated desktop PC game heartbeats toward Hours Played and Unique Games badges. Violates Discord ToS. |
| `Compress big files` | On | Photos, videos and audio over Discord's file size limit are made smaller to fit as you send them, instead of being refused. |
| `Confirm before calling` | Off | Asks before starting voice or video calls so you never dial by accident, or skips Discord's call prompt. |
| `Confirm before reacting` | Off | Asks before adding reactions on older messages or tap-reactions so scrolling never adds accidental reactions. |
| `Confirm leaving group DMs` | On | Always show Discord's confirmation alert before leaving a group DM, even if you previously dismissed it. |
| `Copy Spotify track & cover art` | Off | One-tap menu on user profiles to copy the song/artist, track URL, open in Spotify, or download 640px album cover art. |
| `Copy bot & webhook embeds` | On | Adds a Copy Embed action to message hold menus to copy formatted embed titles, fields, descriptions, and links. |
| `Copy code blocks` | On | Adds a Copy code block row to message hold menus to copy fenced code blocks cleanly without surrounding text. |
| `Copy profile bios` | On | Hold a bio to select and copy it. |
| `Copy profile info & connections` | Off | One-tap copy sheet on user profiles for bio, display name, pronouns, status, and linked platform accounts. |
| `Custom & local add-ons` | Off | Opt-in, Safe-Mode-guarded loader to import and run local .js add-ons or scripts in an isolated sandbox. |
| `Custom Rich Presence` | Off | Rich Presence Studio: custom Playing/Streaming/Listening/Watching/Competing status with images, 2 clickable buttons, party size, timers, and saved profiles. |
| `Custom branding` | Off | Optional: Install side-by-side next to stock Discord, or pick a custom app name, icon color, and icon picture. Leave OFF to keep the normal Discord name and package. |
| `Custom idle time` | Off | Choose how long Discord waits before setting you to Idle, or never. Discord's own time is 10 minutes. |
| `Custom in-app branding` | Off | Customize Bettercord's Settings title, Hub wordmark, and optional chat input placeholder live inside Discord. |
| `Custom status presets` | Off | Save unlimited Discord custom statuses (emoji, text, expiry, and online/idle/DND presence) and switch in one tap. |
| `Custom themes` | On | Install color themes from a link and switch between them. Works with compatible community JSON themes. |
| `Custom wallpapers` | Off | Upload a custom wallpaper from your device or URL with live preview, scaling, position, blur, brightness, and per-channel or full-UI scope. |
| `Delete without a trace` | Off | Account risk: Blanks your message before deleting it, creating extra rapid API calls per delete. |
| `Detailed message reactors` | On | Adds a View all reactors sheet to message hold menus that auto-loads reactors with one-tap ID copying. |
| `Direct friend invite links` | Off | Create, share, and revoke direct discord.gg friend invite links straight from Bettercord settings. |
| `Disable advertising identifiers` | On | Stops Discord and AppsFlyer from reading your Google advertising ID. Always on once patched. |
| `Disable analytics` | On | Stops Discord's usage tracking and the analytics events it uploads. Always on once patched. |
| `Disable crash reporting` | On | Stops crash reports, screenshots and system logs from being sent to Sentry. Always on once patched. |
| `Disable install attribution` | On | Stops AppsFlyer from tracking how you installed the app. Some invite links that open before install may not work. |
| `Disable telemetry and touch logging` | On | Stops performance tracking, per-screen smoothness stats and records of what you tap. Always on once patched. |
| `Discord Achievements` | On | Client-side Discord achievements inspired by ilickft's earlier community achievements concept — earn trophies as you chat, react, join calls, and customize Bettercord. |
| `Discord timestamp builder` | On | Build and copy or insert <t:unix:style> Discord dynamic timestamps with live preview and quick date presets. |
| `Double-tap to reply` | Off | Double-tap a message to reply, or your own to edit it. Triple-tap your own to delete it. Based on Geastures+ by kmmiio99o. |
| `Download voice messages` | On | A Download button under each voice message saves it to your phone. Based on VoiceDownload by puv. |
| `Edit messages on this phone` | Off | Hold any message and change how it reads to you. Only you see the change. |
| `Edit servers locally` | Off | Give any server your own name and icon. Only you see them. Based on EditServers by mwittrien. |
| `Edit without "(edited)"` | Off | Account risk: Edit a message without the "(edited)" tag by re-sending and deleting the old one (extra API calls; latest message only). |
| `Enhanced Developer Mode` | On | Keeps Developer Mode enabled everywhere and adds quick Copy Mention and Copy Link + ID actions to hold menus. |
| `Exact message timestamps` | Off | Shows seconds in message timestamps and exact edit times next to edited messages. |
| `Expand the message bar` | Off | Adds a button to the top right of the message bar that opens it up tall, so you can see much more of what you're typing. |
| `Fake deafen` | Off | Look deafened in a call while you can still hear. Choose whether your mic stays muted. |
| `Fast delete channels` | Off | Account risk: Delete a channel without confirmation or from its hold menu. Needs Manage Channels. Permanent, no undo. |
| `Favourite any image or video` | On | Star any image or video to keep it in your GIF favourites. |
| `Fix link previews` | On | Links to X, Instagram, TikTok, Tumblr and more show the post. Links you send go through an embed service like FxTwitter, without tracking, and X and Bluesky posts can be translated. Inspired by FixEmbed by the ShiggyCord team. |
| `Fix unknown mentions` | Off | @unknown-user mentions are looked up and show the person's name. Based on ValidUser by fshin, o.oer and kmmiio99o. |
| `Force Krisp fullband noise cancellation` | Off | Client-only: Unlocks Discord's Krisp fullband voice noise cancellation option locally on Android devices. |
| `Freeze animated stickers` | Off | Stops looping animated stickers in chat until you tap them, saving battery and reducing visual clutter. |
| `Full typing usernames` | Off | Shows full usernames and exact counts in the typing indicator bar instead of "Several people are typing...". |
| `Full-screen chat in landscape` | Off | Chat fills the screen sideways. Swipe from the left for servers and channels. |
| `Hide Nitro and Shop upsells` | On | Hides pop-up Nitro prompts, Shop banners, Super Reaction sheets and emoji search upsells. |
| `Hide blocked or ignored messages` | Off | Removes the "blocked messages" and "ignored messages" rows from chat, and can hide replies to them too. From Rain. |
| `Hide profile cosmetics` | Off | Hide avatar decorations, profile effects, nameplates, and server clan tags across chat and profiles. |
| `Hide system messages` | Off | Filters noisy join, boost, pin, thread creation, and poll result system notices from chat. |
| `Hide typing indicator` | On | Others won't see when you're typing. You still see when they are. |
| `HypeSquad house` | Off | Join or leave a HypeSquad house (Bravery, Brilliance or Balance) from Bettercord settings. Discord limits how often you can change house. |
| `Icon packs` | Off | Replace Discord's icons with community icon packs or a custom icon pack link. Works with Themes+ icon packs. |
| `Invite link inspector` | On | Inspect any discord.gg or discord.com/invite link from a message's hold menu to view server name, member count, and verification level before joining. |
| `Jump to first message` | On | A button to go straight to the start of a chat, channel or thread. |
| `Keep Bluetooth audio clear in calls` | Off | Headphones stay in music quality in calls. Your phone's mic picks up your voice. |
| `Keep deleted messages` | On | Deleted messages stay in chat, outlined in red, and edited messages show what they said before. Can be kept after restarting. |
| `Keep media playing` | On | Voice messages and audio keep playing when you leave Discord or turn off the screen, and videos pop out into a small window. |
| `Keep screen awake in calls` | Off | Holds Android's native screen wake lock while you are in a voice/video call or stream, and releases it automatically when you leave. |
| `Leave group DMs silently` | Off | Leave group DMs without the "left the group" message. Based on SilentLeave by coder.gg. |
| `Listen along` | Off | Play what a friend is listening to on Spotify, from their profile. Needs Spotify Premium. |
| `Live character counter` | On | Shows a live character count and limit badge (2000/4000) in the chat composer while typing. |
| `Live voice call timer` | Off | Shows an always-visible live elapsed call duration timer in voice channels and call headers. |
| `Load full-quality images` | Off | Pictures in chat and full screen load as uploaded, not as Discord's smaller, compressed copy, and profile pictures stay sharp. Based on Uncompressed Discord Images by Knewest and HighResProfileImages by Kawtious. |
| `Local friend nicknames` | Off | Set private local nicknames for anyone on your device—visible in chat messages and profile menus without changing server nicknames. |
| `Local keyword highlights` | Off | Highlights messages matching custom keywords or phrases locally in chat and notifies you without needing an @mention. |
| `Local message bookmarks` | Off | Save unlimited messages on this phone from any message menu, search them and jump back later with no Nitro required. |
| `Material You colors` | Off | Colors Discord to match your wallpaper, in light and dark. Wallpaper colors need Android 12 or newer. |
| `Message highlights` | Off | Pick bar width and colors for replies, mentions and deleted messages. |
| `Message reminders` | Off | Schedule local reminders on any message from the hold menu and jump straight back to it when it's due. |
| `Mutual group DMs` | Off | Profiles show the group DMs you share with that person. |
| `Open Spotify links in app` | Off | Routes open.spotify.com links directly into the native Spotify Android app via spotify: URIs. |
| `Pastel name colors` | Off | Names without a role color get a soft pastel one. |
| `Pause invites` | Off | Hold a server's icon to pause its invites until you resume them, to stop a raid. Needs Manage Server. |
| `Performance & Speed Booster` | On | Stops scroll-time impression/telemetry trackers, pauses idle animated media, trims image cache, and suppresses nag surveys. |
| `Permissions viewer` | Off | Hold any server, channel, or user profile to inspect all resolved Discord permissions and role sources. |
| `Persistent message drafts` | On | Saves unsent message drafts locally on your phone so they survive Discord restarts and restores them automatically. |
| `Personal note badges` | Off | Shows a subtle indicator on messages from people you've saved a personal Discord note on, with quick note viewing from hold menus. |
| `Pin DMs to top` | Off | Pin favorite direct messages and group DMs to the top of your Direct Messages list. |
| `Pinned favorite channels` | On | Star any text or voice channel from its hold menu into a 1-tap Favorite Channels list. |
| `Pitch-black AMOLED theme` | On | Built-in pure #000000 OLED dark theme across React Native and native chat surfaces without needing an external theme URL. |
| `Platform spoof` | Off | Account risk: Spoofs Gateway identify payload as desktop, web or console instead of mobile. Violates Discord ToS; use at your own risk. |
| `Prevent AFK voice disconnect` | On | Keep your voice call connected instead of automatically disconnecting after prolonged idle or bandwidth timeouts. |
| `Prevent voice note cancel` | Off | Stops accidental gesture slips or switching apps from cancelling a voice message recording. |
| `Preview Discord message links` | On | Hold any message containing a discord.com/channels/... link to inspect the linked message or jump straight to it. |
| `Preview servers without joining` | Off | Open a server from its ID or invite link and read it without joining. Based on GuildLurk by fshin. |
| `Quick privacy toggles` | On | One-tap controls in Bettercord Hub & settings for Online/Idle/DND/Invisible status, Activity Sharing, Hide Typing, and Stealth mode. |
| `Quick reply snippets` | On | Save reusable reply templates and send or insert them from any message's hold menu in one tap. |
| `Quick text macros & timestamps` | Off | Expand /shrug, /tableflip, /lenny, dynamic /ts Discord timestamps and your own custom chat macros without touching code blocks. |
| `Quick text transforms` | Off | Transform messages or drafts into mock case, letter spoilers, l33tspeak, uppercase, or code blocks. |
| `Quote & forward anywhere` | Off | Forward any message (text, attachments, embeds, and attribution) to any DM or channel, bypassing forward restrictions. |
| `Read all button` | Off | A button under Direct Messages that marks servers, DMs or both as read. |
| `Recent channels & DMs switcher` | On | Tracks your last 20 visited channels, threads, and DMs with a searchable quick-jump list and one-tap Jump to Previous Chat. |
| `Reduce chat animations` | Off | Disables heavy super reaction burst animations and custom animated typing indicators. |
| `Remove anything` | Off | Tap a button you never use to remove it, right where it is: turn on removal mode, then tap the red X on the voice message, attach, gift, call, video, search, Quests, Shop or Nitro buttons, the Quests banner, attach menu items, message menu rows and quick reactions, profile menu items, Settings rows and more. Bring them back any time in Bettercord. |
| `Reply without pinging` | Off | Replies start with the ping off, so nobody gets pinged unless you turn it on. |
| `Reveal masked links` | On | Appends the real destination domain next to disguised Markdown links in chat to prevent phishing and rickrolls. |
| `Reverse image search` | Off | Hold any image, sticker, or profile avatar to search it instantly in Google Lens, SauceNAO, TinEye, IQDB, or Yandex. |
| `Role info and member viewer` | Off | Tap any role on a profile to view its color hex, ID, mention, and cached server members with that role. |
| `Save avatars and server icons` | On | Download or copy high-resolution user avatars, banners, and server icons from profile and server menus. |
| `Save emojis & stickers` | On | Download custom emojis and stickers to your gallery or copy their full-resolution CDN links straight from tap sheets. |
| `Scheduled quiet hours` | Off | Automatically silences in-app message banners and sounds during a daily schedule without changing your online status. |
| `Selective copy and quote` | On | Select and copy part of any message, or quote it into your draft or clipboard from its hold menu. |
| `Send Nitro stickers and emojis as links` | On | Client-only: Sends Nitro emojis and stickers as image links instead of real server-entitled Nitro reactions. |
| `Send audio as voice messages` | Off | Audio files are sent as voice messages. Android 10 or newer. |
| `Send long messages` | Off | Type past the character limit. Long messages are sent in parts, split between lines or words. Based on SplitLargeMessages by sunnie. |
| `Send silent messages` | Off | Sends messages silently without push notifications (@silent), with a quick toggle option. |
| `Server info` | Off | Hold a server's icon to see its details, boosts and friends there. Based on ServerInfo by fshin. |
| `Server member & online count` | Off | Displays live online and total member counts in server menus and headers using GuildMemberCountStore. |
| `Share message as quote` | On | Adds a Share as quote action to message hold menus to send a formatted quote to any Android app via the system share sheet. |
| `Show device indicators` | Off | Desktop, mobile, web, console or VR icons next to names, colored by status. |
| `Show file sizes when attaching` | On | Photos and videos in the picker show their size. |
| `Show hidden channels` | On | Channels you can't open appear with a lock. Only their name and dates show, not messages. |
| `Show me your name` | Off | Displays @username next to display names and server nicknames in chat messages. |
| `Show owner and mod tags` | Off | Shows an Owner, Admin, Manager or Mod tag next to people's names in chat. Based on StaffTag by mwittrien. |
| `Show timeout duration` | Off | A tag next to timed-out people says how long until they can talk again. Based on ShowTimeoutDuration by Ven. |
| `Skip block/ignore confirmation` | Off | Skips Discord's multi-step confirmation sheets for instant one-tap blocking and ignoring. |
| `Skip delete confirmation` | Off | Messages and link previews are removed right away, with no "Are you sure?". It can't be undone. |
| `Skip pin confirmation` | Off | Pins and unpins messages without asking first. Based on NoConfirmPin by Skamt. |
| `Skip server onboarding` | Off | Automatically dismisses mandatory multi-page server onboarding quizzes when opening Community servers. |
| `Spoiler & spam word filter` | On | Automatically hides or spoiler-blurs incoming messages matching your custom spoiler, keyword, or spam filter list. |
| `Startup & memory profiler` | Off | Surfaces measured Discord cold-start phase timings, live Hermes JS heap stats, and one-tap cache trimming. |
| `Tap mentions to open profiles` | Off | Tap an @mention in the message bar to see who it is. Based on ClickableMentions by mwittrien. |
| `Translate messages` | Off | Messages in other languages show in yours. Their text is sent to Google Translate, without your account. |
| `Translate outgoing messages` | Off | Translate messages you send via /tr <lang> or auto-translate mode using Google Translate while keeping mentions, emojis, and code intact. |
| `Unfriend & request guard` | Off | Configure extra confirmation before removing friends or enable one-tap friend request cleanup. |
| `Unlock 1080p/60fps streaming` | On | Client-only: Unlocks client stream quality controls (up to 1080p/60fps) and applies the Android 14-17 screenshare ForegroundService fix. Server-side Nitro caps may still apply. |
| `Unlock Discord experiments` | On | Adds Dev Tools to Settings, to try features Discord is still testing. Only on this phone. Based on Experiments by maisy. |
| `Unlock Nitro themes` | On | Client-only: Use Discord's gradient themes in Settings > Appearance without Nitro. Only this phone sees them. |
| `Unlock Spotify free features` | Off | Client-only: Bypasses Spotify Premium checks inside Discord and falls back to launching tracks directly in your Spotify app. |
| `Unlock app icons` | On | Client-only: Use any Discord app icon in Settings on this device without Nitro. |
| `Unlock soundboard sounds` | On | Client-only: Unlocks cross-server soundboard buttons & previews with local audio download/send fallback when Nitro is required. |
| `Unread & mentions inbox` | On | Browse all servers, channels, and DMs with unread mentions or messages in one inbox and jump straight to any chat. |
| `Use your phone's emojis` | Off | In chat, reactions and the emoji picker, or from an emoji font you import. |
| `Use your phone's font` | Off | Replaces Discord's font everywhere with your phone's or one you import. Android 9 or newer. |
| `User activity notifications` | Off | Shows a notice when chosen friends or users change status, start typing or send a message. Based on UserNotif by cywrx and coder.gg. |
| `User and server reviews` | Off | Read and write reviews on profiles and servers, from the community ReviewDB service (manti.vendicated.dev). |
| `User local timezones` | Off | Save a contact's timezone locally and see their current local time right beside their name in chat. |
| `View raw data` | On | Hold a message, channel, server, person or role to read its raw data as JSON and copy it. Email and phone number are left out. |
| `Voice call sleep timer` | On | Set a 15-120 minute countdown that automatically disconnects you from voice calls with a 1-minute warning. |
| `Voice channel join & leave alerts` | Off | Shows an in-app toast when someone joins or leaves your current voice call and keeps a recent activity log. |
| `Voice channel options` | Off | Choose the volume, audio output and sounds for voice channels. |
| `Voice channel status editor` | Off | View, edit, or clear Voice Channel Status text from mobile voice panels and channel hold menus. |
| `Voice volume boost (up to 400%)` | On | Raises per-user and stream voice volume sliders above Discord's 200% cap up to 300%, 400%, or 500%. |
