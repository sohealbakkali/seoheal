---
slug: seo-reporting-leads
title: "SEO KPIs for lead generation: track the calls, then the clicks"
seo_title: "SEO KPIs for Lead Generation and Reporting · SEOheal"
description: "The SEO KPIs for lead generation I plan around: call taps, WhatsApp taps and forms tracked in GA4, then appointments, in a monthly report a manager will read."
keyword: SEO KPIs for lead generation
secondary_keywords: ["track call clicks GA4", "track WhatsApp clicks", "SEO reporting for leads", "GTM call tracking"]
intent: Informational
published: 2026-12-27
updated: 2026-12-27
draft: false
extra_schema: ""
cluster: measure
hub: true
answer: "The best SEO KPIs for lead generation are the actions that bring business: call taps, WhatsApp taps, form submits and the appointments that follow. Track the first three as GA4 key events with Google Tag Manager, add Google Business Profile calls and directions, and confirm appointments from the business's own records. Clicks, impressions and rankings sit below them and explain why the lead numbers moved."
related: [google-search-console-guide, content-refresh, symptom-blogs-traffic-vs-patients, google-business-profile-guide]
sources:
  - name: "Tag Manager Help: Click trigger"
    url: https://support.google.com/tagmanager/answer/7679320
  - name: "Tag Manager Help: Set up Google Analytics events in Tag Manager"
    url: https://support.google.com/tagmanager/answer/13034206
  - name: "Tag Manager Help: Preview and debug containers"
    url: https://support.google.com/tagmanager/answer/6107056
  - name: "Google Analytics Help: Mark events as key events"
    url: https://support.google.com/analytics/answer/13128484
  - name: "Google Analytics Help: Recommended events"
    url: https://support.google.com/analytics/answer/9267735
  - name: "Google Analytics Help: Enhanced measurement events"
    url: https://support.google.com/analytics/answer/9216061
  - name: "Google Ads Help: Measure phone number clicks on a mobile website"
    url: https://support.google.com/google-ads/answer/6095878
  - name: "Google Business Profile Help: Understand your Business Profile performance and insights"
    url: https://support.google.com/business/answer/9918094
  - name: "NMC Guidelines on Ethical Advertising and Public Communication, 6 October 2026 (copy hosted by Medical Dialogues)"
    url: https://medicaldialogues.in/pdf_upload/2026/10/07/nmc-guidelines-on-ethical-advertising-and-public-communication-478642.pdf
  - name: "Aleyda Solis: SEO Reporting to Impress (WTSFest deck)"
    url: https://speakerdeck.com/aleyda/seo-reporting-to-impress-how-to-successfully-report-your-seo-efforts-and-results-number-wtsfest
---

Before you send this month's SEO report, look at the first number in it. If it's a ranking, move it down.

My manager judges my work by leads and appointments, so the questions that count are simple ones. Did the phone ring? Did people book? A chart with positions up, impressions up and a green arrow on clicks doesn't answer either of them.

So the SEO KPIs for lead generation I plan around start with calls, WhatsApp taps, forms and appointments. Clicks and impressions sit under them. Rankings come last, and only to explain why the top numbers moved.

## Why traffic and rankings are weak KPIs on their own

Traffic and rankings show that people can find you. Whether anyone called is a separate question, and for a clinic, hospital or any local business it's the only one the owner asks.

My own lesson here was a leg-swelling blog that got 2,777 clicks and no calls I could trace, and I've written up [why symptom blogs bring traffic but not always patients](symptom-blogs-traffic-vs-patients.html). In a traffic report that blog is a win. In a leads report it barely shows up.

There's a second reason to look past traffic: fewer searches end in a click than before. [SparkToro's 2024 zero-click study](https://sparktoro.com/blog/2024-zero-click-search-study-for-every-1000-us-google-searches-only-374-clicks-go-to-the-open-web-in-the-eu-its-360/), built on Datos clickstream data from September 2022 to May 2024, found that 58.5% of US Google searches ended with no click, and SparkToro itself notes the page may now be outdated. In a 300,000-keyword study, [Ahrefs found](https://ahrefs.com/blog/the-great-decoupling/) that an AI Overview on the results page went with a 34.5% lower click rate, which shows a link and doesn't prove cause.

So impressions can climb while clicks drop, and clicks can climb while calls stay flat. It's like a hospital counting how many people walked past the gate and never asking how many came in.

## SEO KPIs for lead generation: the four-step ladder

SEO numbers work like a ladder. Each step needs the one below it, but only the top two bring in business.

| Step | Question | KPI | Where it lives | What it cannot see |
|---|---|---|---|---|
| 1. Seen | Do people see us? | Impressions | Search Console, Business Profile views | Whether they cared |
| 2. Chosen | Do they pick us? | Clicks, CTR | Search Console, Business Profile website clicks | What they did next |
| 3. Acted | Do they reach out? | Call taps, WhatsApp taps, form submits, direction requests | GA4 key events, Business Profile | Whether the call connected |
| 4. Booked | Did it become business? | Appointments, walk-ins | Front desk register, CRM, the business | Nothing, but it needs the business to record it |

### Impressions come first

Every time your site appears in Google results, Search Console counts an impression. It's the earliest sign a page is working at all. On a multi-speciality hospital's site, impressions went from 32.6K to 351K a month, and that gave everything further up the ladder something to build on. The full numbers are on [my results page](../work.html).

### Then clicks, and CTR

A click, in Search Console's terms, is someone clicking through to your site from Google results, and CTR is clicks divided by impressions. Plenty of impressions with few clicks usually means the title and snippet aren't convincing, or Google already answered the question on the results page.

### Where lead generation actually starts

Actions are the first step that brings business. For a local business, count a tap on a phone number, a tap on a WhatsApp button, a form submit, and a direction request on the Business Profile.

Mobile makes this step bigger. Across the 5 client sites I worked on, about 80% of clicks came from mobile, and on a phone the call button is the conversion.

### The number no Google tool sees

Appointments are the top step, and no Google tool can see them. GA4 stops at the tap. It can't tell if the call connected, if the person booked, or if they turned up. That last step lives with the business.

### Proxies have their place

Some SEOs translate results for leadership with proxies like share of voice, traffic value and branded search, and [Ahrefs' guide to those metrics](https://ahrefs.com/blog/mba-metrics-for-seo/) is honest that each one is "a correlation or a leading indicator". A big brand with long sales cycles may have nothing but proxies. A local, appointment-based business can usually count calls, forms and bookings directly, so on this page those come first and proxies sit below.

> **Soheal says:** I called 40 shopkeepers a day. Now I build pages so the customers call instead.

### One caution for healthcare: measure leads, don't bill per patient

If you do SEO for doctors or hospitals in India, judging the work by leads is fine. Tying your fee to each patient is a different matter. The National Medical Commission's guidelines on ethical advertising, dated 6 October 2026, say in clause 8.1(viii) that a doctor shall not enter an agency arrangement with "payment or consideration being linked to the procurement or referral of individual patients" ([copy hosted by Medical Dialogues](https://medicaldialogues.in/pdf_upload/2026/10/07/nmc-guidelines-on-ethical-advertising-and-public-communication-478642.pdf)).

So use lead numbers to judge whether the SEO is working, and keep the fee as a fixed retainer or project price. That's my reading as an SEO, not legal advice. Have the doctor's or hospital's compliance or legal person check any pay arrangement before you sign it.

## How to track call taps with Google Tag Manager and GA4

Fire a GA4 event in Google Tag Manager whenever someone clicks a "tel:" link, then mark that event as a key event in GA4. Know the limit going in: Google's own Ads help says this kind of setup "only tracks clicks on your phone number, not actual phone calls."

A phone link on a website is a normal link with a "tel:" address, and that's what the trigger listens for.

### Setting it up in Tag Manager

1. **Create the trigger.** Go to Triggers, click New, then Trigger Configuration, and choose **Just Links**. Google's [click trigger help](https://support.google.com/tagmanager/answer/7679320) says this type tracks clicks on HTML link elements only.
2. **Narrow it.** Under "This trigger fires on", choose **Some Clicks** and add the condition **Click URL contains tel:**. The condition uses the built-in Click URL variable. If it doesn't show in the dropdown, switch on the click variables in your container's built-in variables.
3. **Create the tag.** Go to Tags, click New, and pick the tag type **Google Analytics: GA4 Event**. Enter your GA4 Measurement ID.
4. **Name the event.** Use one clear name and keep it for every site, for example `click_to_call`. A custom name like this creates a custom event.
5. **Attach the trigger.** In Triggering, pick the call trigger you made.
6. **Test it.** Click **Preview** to open Tag Assistant, enter the site URL, click Connect, then tap the phone number and check that your tag fired.
7. **Publish.** Click Submit, choose Publish and Create Version, name it, and publish.
8. **Check GA4.** Open the Realtime report and look for the event.
9. **Mark it as a key event.** In GA4, go to Admin, then Events under Data display. Find the event and click the star.

Two notes from Google's [key event help](https://support.google.com/analytics/answer/13128484). A standard GA4 property can have up to 30 key events (as of Dec 2026), so pick the few that count. And marking an event as a key event doesn't change old data: it counts from that day on, and standard reports can take up to 24 hours to show it.

## How to track WhatsApp taps

Plenty of business websites in India put a WhatsApp button right next to the phone number. Track only calls and you miss every lead that came through that button.

The idea is the same as calls: a click trigger, a GA4 Event tag and a key event. WhatsApp buttons come in more shapes than phone links, though, so do the first step properly and the rest is easy.

### Step 1: find out what your button really is

Open the live page on a computer, right-click the WhatsApp button and copy the link address. On a phone, long-press it. One of two things happens.

- **You get a link.** WhatsApp chat links usually start with `https://wa.me/` or `https://api.whatsapp.com/send`, and some sites use `web.whatsapp.com` or a `whatsapp://` app link. Any of these is a normal link, so a Just Links trigger will see the tap. Copy the actual link from your site and check which kind it is.
- **There's nothing to copy.** The button is drawn by a chat widget with JavaScript, so it isn't a plain link. Skip to "When the button is a chat widget" below.

### Step 2: check that Tag Manager can read the link

The trigger condition uses **Click URL**, the built-in variable that holds the address of the link that was clicked. If Click URL isn't in the condition dropdown, switch on the click variables in your container's built-in variables. Switch on Click Text, Click ID and Click Classes at the same time, since you'll need them if the widget route comes up.

### Step 3: create the trigger

1. Go to Triggers, click New, then Trigger Configuration, and choose **Just Links**.
2. If the WhatsApp link opens in the same tab, tick **Wait for Tags**. Google's help says it makes the trigger wait until tags have fired or a timeout has passed, which gives your tag time before the page changes.
3. Under "This trigger fires on", choose **Some Clicks**.
4. Add one condition. If your site only uses wa.me links, **Click URL contains wa.me** is enough. If it mixes link types, use **Click URL matches RegEx** with this pattern:

```
wa\.me|whatsapp\.com|whatsapp:
```

It catches `https://wa.me/91...`, `https://api.whatsapp.com/send?...`, `https://web.whatsapp.com/...` and `whatsapp://send?...`, and skips your normal pages and `tel:` links. The `\.` means a real full stop; my [regex guide](regex-for-seo.html) explains the symbols.

5. Name it something you'll recognise later, like "Click, WhatsApp", and save.

### Step 4: create the GA4 Event tag

Go to Tags, click New, and choose **Google Analytics: GA4 Event**, as set out in Google's [guide to GA4 events in Tag Manager](https://support.google.com/tagmanager/answer/13034206). Enter your Measurement ID and set **Event Name** to `click_whatsapp`. Use the same name on every site you manage so your reports line up. Under Triggering, pick the WhatsApp trigger and save.

You don't need a parameter to see which page the tap came from, because GA4 records the page with every event. Keep phone numbers and message text out of the event; they're personal data or close to it.

### Step 5: test, publish and mark it

1. Click **Preview**. Tag Assistant opens in a new tab. Enter your site URL and click **Connect**, and your site opens showing "Connected" ([preview help](https://support.google.com/tagmanager/answer/6107056)).
2. Tap the WhatsApp button on the connected site, go back to Tag Assistant, and check that the `click_whatsapp` tag fired once for that click. Tap the phone number and a normal link too, and make sure the WhatsApp tag stays quiet for those.
3. Click **Submit**, choose **Publish and Create Version**, give the version a name like "WhatsApp tap tracking", and click **Publish**.
4. In GA4, open the Realtime report and tap the button again from your phone. Realtime updates within a few minutes.
5. Once `click_whatsapp` shows in Admin, Data display, Events, click its star to make it a key event. Standard reports can take up to 24 hours to catch up.

### When the button is a chat widget

If the Just Links trigger never fires in Preview, the button isn't a plain link. Google's own GA4 event example uses an **All Elements** trigger for a button click, so switch to that.

1. Make an All Elements trigger with **Some Clicks**, and leave the condition empty for now.
2. In Preview, tap the widget's button. In Tag Assistant, select that click and read what Click ID, Click Classes and Click Text show for it.
3. Pick the one that's stable and specific to the button, such as a class with "whatsapp" in it, and set the condition to that. Click Text works too, but it breaks the day someone renames the button.
4. Point your `click_whatsapp` tag at the new trigger, test again, then publish.

If Tag Assistant shows nothing at all when you tap the widget, it may sit inside a frame that Tag Manager can't see into. Ask the widget provider whether it sends its own events to GA4, or ask your developer.

GA4 also has an automatic outbound click event in enhanced measurement. Google's [enhanced measurement help](https://support.google.com/analytics/answer/9216061) says it fires for links leading away from your domain, and it says nothing about tel: or WhatsApp app links. Don't count on it for this; build the trigger above and test it.

### What a WhatsApp tap can't tell you

A tap opens WhatsApp. It doesn't mean a message was sent. Once a month, compare your `click_whatsapp` count with the number of new chats in the business's WhatsApp inbox. If taps are high and chats are low, people are opening WhatsApp and backing out, and the button probably needs a clearer prefilled message or a better spot on the page.

## How to track form submits

Use a Form Submission trigger in Tag Manager, send the event as `generate_lead`, and mark it as a key event. `generate_lead` is one of Google's recommended event names for lead generation.

### Building the trigger

1. In Tag Manager, go to Triggers, New, Trigger Configuration, and choose **Form Submission**.
2. Tick **Check Validation** so the trigger fires only when the form is sent successfully. Without it, failed attempts count too.
3. Tick **Wait for Tags** so the tag has time to fire before the next page loads.
4. Under "This trigger fires on", choose **Some Forms** and limit it to the page or form you care about.
5. Create a **Google Analytics: GA4 Event** tag with the event name `generate_lead`.
6. Preview, submit a test entry with proper details, publish, and mark the event as a key event.

### Why generate_lead

Google's [recommended events](https://support.google.com/analytics/answer/9267735) include a full set for leads: `generate_lead`, `qualify_lead`, `disqualify_lead`, `working_lead`, `close_convert_lead` and `close_unconvert_lead`. Sending recommended events with their set parameters gives the most detail in reports.

Most small businesses only need `generate_lead` at first. The other names start earning their keep once a CRM tracks what happens after the lead.

### A quick funnel check

GA4 also has automatic `form_start` and `form_submit` events in enhanced measurement. A funnel exploration with four steps, home page view, form page view, form start and form submit, shows where people drop off.

Lots of people starting the form and few finishing it means the form is the problem, and your SEO did its job.

### Thank-you page option

Some forms don't play well with the Form Submission trigger. A common fix is a thank-you page that loads only after a successful submit, with a page view trigger on that URL as your lead event. Ask your developer which way fits your site.

## The tracking test checklist

Before you trust any lead number, test every event once by hand. A dashboard built on broken tracking looks clean and tells you nothing.

| Check | How | Pass when |
|---|---|---|
| Call tap fires | Preview mode, tap the number | Tag shows as fired once |
| WhatsApp tap fires | Preview mode, tap the button | Tag shows as fired once |
| WhatsApp tag stays quiet elsewhere | Preview mode, tap the phone number and a normal link | WhatsApp tag doesn't fire |
| Form fires only on success | Submit once empty, once filled | Fires on the filled one only |
| Events reach GA4 | Realtime report | Event name appears |
| Key events are starred | Admin, Events | Star is on for each |
| Names match across sites | Compare containers | Same name everywhere |
| No personal data sent | Check event parameters | No names, phones or emails |

Making sure no personally identifiable information is collected is your job, and enhanced measurement doesn't do it for you.

Test the call button with your own phone, too. If you wouldn't defend a number in front of your boss, it shouldn't be in the report.

## Google Business Profile: calls and directions

The Business Profile performance page shows calls, direction requests, website clicks, messages and bookings. For local businesses, a lot of these actions happen without any website visit. Each number still counts a tap, and a tap isn't a customer yet.

Google's [performance help](https://support.google.com/business/answer/9918094) defines them like this:

| Metric | Google's meaning |
|---|---|
| Calls | Times a customer clicked the call button on your profile |
| Directions | How many people asked for directions (Google says it adjusts for repeat taps, cancels and spam) |
| Website clicks | Clicks on the website link on your profile |
| Messages | Number of different message conversations |
| Bookings | Bookings completed through a booking provider |
| Views | People who viewed your profile on Search and Maps, counted once per person per day |
| Searches | Search terms people used to find you, updated monthly and up to 5 days late |

When you report these, remember that profile calls are taps, same as on the website. Nobody knows from this number whether the call connected, let alone whether a patient booked. Performance data also includes both organic results and Google Ads, so if the business runs ads, say so in the report. And watch the overlap: a profile website click can also show up in GA4 as a visit, so don't add the two together as separate leads.

### Pulling the numbers

For one profile, search "my business" on Google, open Performance, pick a date range, and click Apply. For several profiles, go to Business Profile Manager, tick the profiles, click Actions, then Insights, and download the report.

### Linking Business Profile to GA4

GA4 can now show Business Profile numbers next to website data. In GA4 Admin, under Product links, open Google Business Profile links and click Link. You need Editor or Administrator in GA4, and Owner or Manager on the profile.

The limits matter. Data is added up across all linked profiles with no split per location, you can't use these metrics in explorations or filter them, and it only shows the last 6 months even if you pick a longer range (as of Dec 2026). For a multi-location business, the download from Business Profile Manager is still the better source per location.

For setting up and fixing the profile itself, see my [Google Business Profile guide](google-business-profile-guide.html).

## How to report calls and appointments to a manager

A good monthly report opens with leads and appointments, explains why they moved, and ends with what you'll do next. Rankings go in as supporting detail.

[Aleyda Solis's talk on SEO reporting](https://speakerdeck.com/aleyda/seo-reporting-to-impress-how-to-successfully-report-your-seo-efforts-and-results-number-wtsfest) gives a report three jobs: share the results, explain why they happened, and drive the next action. She also makes the point that hiding bad months costs you trust.

I've had a month like that. I once planned a 90-day action plan that I was sure would bring leads and calls, and the strategy didn't work. I didn't give up on it. I sat down, audited what still wasn't working, and within 14 days I had planned and started running a new strategy to get more traffic. The report for a month like that should say plainly what didn't work and what you changed, because that's the part the owner needs to trust you next month.

### The order I recommend

1. Appointments and walk-ins that came from search (from the business's records)
2. Call taps, WhatsApp taps and form submits (GA4 key events)
3. Business Profile calls, directions and website clicks
4. Search Console clicks and impressions, with the pages that moved
5. Rankings, only to explain steps 1 to 4
6. What I will do next month, and why

### A copy-ready monthly template

| Section | This month | Last month | Note |
|---|---|---|---|
| Appointments from search (business records) | | | How they were confirmed |
| Website call taps | | | |
| Website WhatsApp taps | | | |
| Website form submits | | | |
| Business Profile calls | | | Includes ads if running |
| Business Profile direction requests | | | |
| Organic clicks (Search Console) | | | |
| Organic impressions (Search Console) | | | |
| Top 3 pages by key events | | | |
| What changed and why | | | One line per change |
| Next month's 3 actions | | | Tied to a lead number |

Fill the "Note" column. A number with no reason next to it just gets a "so what?" back.

### Getting the appointment number

This is the hard part, and Google can't do it for you. Businesses usually go one of these ways:

- the front desk asks every new caller "How did you find us?" and writes it in the register,
- a separate phone number used only on the website, so calls to it are easy to count,
- a CRM field for lead source, filled in for every enquiry.

All of them leak. People forget, or answer "Google" for everything. A rough number you can explain still beats no number.

If the business doesn't record it at all, say so in the report. Show steps 1 to 3 and write: "Appointment source not recorded this month." The owner feels the phone ringing. Position 6 they don't feel at all.

## A Looker Studio page for busy readers

Looker Studio can pull Search Console and GA4 into one page with Google's own connectors. Keep it to five blocks with leads at the top. My own Looker Studio skills are basic, and this setup stays basic on purpose.

As of Dec 2026, Google's help pages call Looker Studio by its new name, Data Studio, so you'll see both names.

### Connecting the data

For each source, click Create, then Data Source, and pick the connector.

- **Search Console:** choose your site, then a table, **Site Impression** (site level) or **URL Impression** (page level). One data source can use only one, so make two if you need both. Blank query rows are hidden for privacy, so filter out null values.
- **GA4:** choose the account and property. You need at least Read and Analyze permission. GA4 segments and comparisons don't work through this connector, and heavy reports can hit API quotas.

### The five blocks

1. Scorecards for key events: call taps, WhatsApp taps, form submits.
2. Scorecards for Search Console clicks and impressions, with a date control.
3. One trend line of clicks over time.
4. A top pages table from the URL Impression source.
5. A top queries table.

If the first thing on your dashboard is average position, you built it for yourself and not your reader.

## Where the weekly work fits

The monthly report shows results. Weekly checks catch problems before they hurt the month.

Search Console deserves a short look every week: clicks, queries, pages and anything that broke. The full routine, AI Overviews data included, is in my [guide to using Search Console every week](google-search-console-guide.html).

When a page sits close to page one without getting there, updating it is often faster than writing a new one. That method is in [how to refresh pages that are slipping](content-refresh.html). Rankings earn their place here: a page at position 5 to 10 for a query that brings calls is a good next job.

Some of the sheet work can be automated too; see my [SEO automation notes](seo-automation-n8n-make.html).

## Gaps to admit in the report

This way of reporting doesn't fit every site, and saying where it falls short makes the rest of the report easier to trust.

A brand new site may get no calls in its first months. Impressions and indexed pages are the fair KPIs then, so say that up front.

Information pages are a similar case. A health guide can earn big traffic and few direct calls. Judge pages like that on what they can do, give them a clear next step, and don't promise leads from them.

Every tap number on this page can include misdials, curious taps and repeat taps. Some chat or call buttons built with JavaScript won't fire a link trigger at all, so test before you report. A clinic with a handful of calls a month will swing a lot from one month to the next, so look at three months together.

Ads muddy things as well. Business Profile numbers include ads, and website key events can come from any channel unless you filter to organic search in GA4. And without the business's own records, you can prove steps 1 to 3 of the ladder but never step 4.

## People also ask

### What are the best SEO KPIs for lead generation?
The best ones are the actions that bring business: call taps, WhatsApp taps, form submits, direction requests and confirmed appointments. Under those, track clicks and impressions from Search Console. Use rankings to explain changes, not as the main result.

### How do I track phone call clicks from my website in GA4?
In Google Tag Manager, create a Just Links click trigger with the condition Click URL contains "tel:" and attach it to a Google Analytics: GA4 Event tag. Test it in Preview, publish, then mark the event as a key event in GA4 Admin. It counts taps on the number, not connected calls.

### Can GA4 track WhatsApp button clicks?
Yes. If the button is a normal link, use a Just Links trigger with Click URL contains wa.me (or a regex that also covers api.whatsapp.com), send a GA4 event like click_whatsapp, and mark it as a key event. If the button comes from a JavaScript chat widget, use an All Elements trigger on the button's ID, class or text instead.

### Does the Google Business Profile call count mean real calls?
No. Google defines Calls as the number of times a customer clicked the call button on your profile, so it doesn't show whether the call connected or turned into a booking. The numbers also include activity from Google Ads.

### Can an SEO agency be paid per patient in India?
Under clause 8.1(viii) of the NMC's 6 October 2026 advertising guidelines, a doctor shouldn't have an agency arrangement where payment is linked to bringing in individual patients. Measure leads to judge the work, keep the fee fixed, and have the client's compliance or legal person check the deal. This is an SEO's reading, not legal advice.

### How do I show SEO leads to my manager or client?
Open the report with appointments and lead actions, then clicks and impressions, with rankings as supporting detail. Add a short reason next to every number and end with next month's actions. If appointment sources aren't recorded, say so instead of guessing.

### Can I see Google Business Profile data inside GA4?
Yes. In GA4 Admin, under Product links, link your Business Profiles. As of Dec 2026, you see calls, directions, website clicks and more, but only added up across profiles and only for the last 6 months.
