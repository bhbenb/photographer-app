# B2 Visuals: website build guide

Hello Elementor + Elementor (free) + 5 free plugins. Follow it top to bottom.

**Files that come with this guide**

| File | What it is |
|---|---|
| `preview/index.html` | The clickable preview (corporate-first homepage + Corporate & Teleprompter service page) |
| `build/b2-custom.css` | All custom CSS. One block, pasted once |
| `build/snippets.html` | Two tiny scripts: header-on-scroll and row arrows |
| `build/schema/*.html` | JSON-LD schema, one file per page, ready to paste |
| `build/robots.txt` | robots.txt content |
| `build/llms.txt` | llms.txt content |
| `assets/b2-visuals-logo.png` | Your logo |
| `assets/placeholders/*.webp` | 11 placeholder stills (1280×720 WebP, made with Magnific) for the hero, the eight service cards, the teleprompter section and the corporate page. Use them until you have your own stills, then swap them out. They're AI-generated, so don't present them as your own past work. |

---

## 0. Before you start

### Placeholders to fill in
Search this guide for `[` and replace each one. Then use them **identically everywhere**.

| Placeholder | Example format |
|---|---|
| `YOURDOMAIN.co.za` | your real domain, without `https://www.` if you don't use www |
| `[PHONE]` | `+27 82 123 4567` (always written exactly like this) |
| `[NUMBER]` (WhatsApp link) | `27821234567` (no +, no spaces, no leading 0) |
| `[EMAIL]` | `hello@yourdomain.co.za` |
| `[PHOTOGRAPHY SITE URL]` | your photo site |
| `[GOOGLE REVIEWS LINK]` | Google Business Profile → "Ask for reviews" → copy link |
| `[GOOGLE BUSINESS PROFILE]` | your profile's Maps link |
| `[FACEBOOK]`, `[YOUTUBE CHANNEL URL]` | full URLs |
| `[SHOWREEL YOUTUBE LINK]` | your full showreel with sound, uploaded to YouTube |
| `[CLIENT]`, `[LINK]` | the Sunninghill teleprompter client and video |
| `[TESTIMONIAL 1–4]` | real client words, name, role, company/artist, photo |

**Your business line (NAP).** Write it exactly like this on every page, in Rank Math, in schema, on Google Business Profile and on Instagram:
> **B2 Visuals** · Johannesburg, Gauteng, South Africa · [PHONE]

### Lines marked [CONFIRM]
I wrote copy from what you told me. Some lines make a promise you should check before you publish:
1. Social media page: do you also write captions, schedule or post for clients?
2. Training & LMS page: which parts you do in-house and which with partners (copy says "we can build", which covers both).
3. Project stories (later, D5) for Krake, Nog Nie and the corporate video need one line on the idea and one result each.

### What you decided
- **Corporate-first production company.** The site leads with business video (corporate & teleprompter, testimonials, social content). Music videos are a clear but secondary service for artists.
- **Small portfolio for now.** No Work page or project pages yet; three music videos play in lightboxes. Part D5/D7 show how to add portfolio pages later.
- **No prices** on the site. Every service page says what changes the price and sends people to the quote form.
- **No promises.** Every job is different. The site never promises timings, results, "no surprises" or fixed deliverables. Benefits are written as "can help". Timelines are "planned with you".
- **A team, not a one-man band.** Copy says "we" and "our team" everywhere. Ben appears as founder on the About page and in real credits only.
- **More than filming.** Eight services: Corporate & Teleprompter, Podcasts & Interviews, Events & Corporate Functions, Training Videos & LMS, Testimonial Videos, Social Media Content, Strategy & Studio Builds, Music Videos.
- **Host: Xneelo / Afrihost**, so the caching plugin is WP Fastest Cache.

### Prepare your media (do this first, it saves time later)
| Asset | Size | Format | Target weight |
|---|---|---|---|
| Hero background loop | 1280×720 (or 1920×1080), 12–20 sec, **no audio track** | MP4 (H.264). Use HandBrake (free): preset "Fast 720p30", untick audio, Constant Quality RF 28–30 | **under 4 MB** |
| Hero poster (first frame of the loop) | 1920×1080 | WebP, quality 75 | under 200 KB |
| Card thumbnails (one per video) | 1280×720 | WebP, quality 75–80 | 80–150 KB |
| Social / tall cards | 800×1000 | WebP | under 100 KB |
| Project backdrops | 1920×1080 | WebP | under 250 KB |
| Testimonial photos | 200×200 | WebP | under 20 KB |
| Team photos (crew on set, Ben as founder) | 1200×800 | WebP | under 120 KB |
| Social share image (Open Graph) | 1200×630 | JPG (some apps don't read WebP) | under 200 KB |
| Favicon | 512×512, just the "b²" mark | PNG | |

**File names and alt text matter for SEO.** Name files like `van-west-vuur-en-vlam-music-video.webp`, never `IMG_4482.webp`. Never put gear or brand names in file names or alt text.

---

## A. Install list and plugin setup

### A1. WordPress basics (5 minutes)
1. **Settings → General:** Site Title `B2 Visuals`. Tagline `Video production company in Johannesburg`. Timezone `Johannesburg`.
2. **Settings → Permalinks:** `Post name`. Save.
3. **Settings → Reading:** "Your homepage displays" → A static page → Homepage: `Home` (create the page first: Pages → Add New → "Home" → Publish).
4. **Settings → Discussion:** untick "Allow people to submit comments on new posts".
5. Delete the "Sample Page" and "Hello world!" post.
6. **Pages → Privacy Policy:** WordPress creates a draft. Edit it to cover POPIA (what the quote form collects, why, how long you keep it, how to ask for deletion), then publish. Link it in the footer.
7. In Xneelo konsoleH / Afrihost ClientZone: turn on **free SSL (Let's Encrypt)** and set **PHP 8.2 or newer**.

### A2. Theme
**Appearance → Themes → Add New → "Hello Elementor"** → Install → Activate.
Then **Appearance → Hello Elementor → Settings** (in some versions: *Hello → Settings*):
- **Disable description meta tag: ON** (Rank Math writes it; this stops duplicates)
- Leave the skip link ON (good for accessibility)
- Header and footer: leave as is (the Header & Footer plugin replaces them)

### A3. Plugins (6, all free)
Plugins → Add New, install and activate in this order:

| # | Plugin | Search for | Why you need it |
|---|---|---|---|
| 1 | **Elementor** | "Elementor Website Builder" | Page builder |
| 2 | **Ultimate Addons for Elementor** (formerly *Elementor Header & Footer Builder*), by Brainstorm Force | "Elementor Header Footer Builder" | Free header and footer templates, a mobile **Navigation Menu** widget, and **Custom Blocks** with shortcodes (your reusable rows) |
| 3 | **Rank Math SEO** | "Rank Math" | SEO, sitemap, Local SEO, breadcrumbs, robots.txt, llms.txt |
| 4 | **Fluent Forms** | "Fluent Forms" | Quote form |
| 5 | **Smash Balloon Social Photo Feed** | "Smash Balloon Instagram" | Latest from Instagram row |
| 6 | **WP Fastest Cache** | "WP Fastest Cache" | Page caching for Xneelo/Afrihost servers |

That's the full list. Don't add a WhatsApp plugin, a slider plugin or an "Elementor addons" pack. Everything else is built with Elementor widgets and the CSS in part C.

### A4. Where a paid tool would normally be used, and the free workaround

| Normally paid | Free workaround in this guide |
|---|---|
| Elementor Pro sticky header | Fixed header via CSS + a 6-line script that adds the solid navy on scroll |
| Elementor Pro Nav Menu | Navigation Menu widget from Ultimate Addons (free) |
| Elementor Pro Theme Builder (one dynamic project template) | One **saved page template** you insert into each new project page and edit |
| Elementor Pro Global Widgets (edit once, update everywhere) | Ultimate Addons **Custom Blocks** + `[hfe_template id='…']` shortcode |
| Elementor Pro Form widget | Fluent Forms (free) |
| Elementor Pro carousels | Horizontal swipe rows built from containers + CSS scroll-snap |
| A "button that opens a video lightbox" | A Video widget with Image Overlay + Lightbox, styled into a pill by CSS (`b2-play-btn`) |
| Smash Balloon Pro carousel | Free grid feed turned into a swipe row with CSS (`b2-insta`) |
| Rank Math Pro video schema / video sitemap | VideoObject JSON-LD pasted on each project page |
| Rank Math FAQ block (Gutenberg only) | Elementor Accordion for the visible FAQ + FAQPage JSON-LD |

### A5. Rank Math setup wizard: exact choices
Rank Math → Dashboard → **Setup Wizard**.

1. **Mode:** choose **Advanced**.
2. **Import:** skip (nothing to import on a new site).
3. **Your Site**
   - "I am…": **Small Business Site**
   - Business Type: **Professional Service** (if it's not listed, pick **Local Business**)
   - Company Name: `B2 Visuals`
   - Logo for Google: upload `b2-visuals-logo.png` (at least 112×112)
   - Default Social Share Image: your 1200×630 JPG
4. **Search Console:** connect your Google account and pick your site (free, and worth it). Analytics is optional.
5. **Sitemaps:** Sitemaps **ON**. Include Images **ON**. Public Post Types: **Pages** only (tick Posts later only if you start a blog; untick Media/Attachments). Public Taxonomies: none.
6. **Optimization (SEO tweaks):** Noindex empty category and tag archives **ON**. Nofollow external links **OFF**. Open external links in new tab **ON**.
7. **Ready:** click **Setup Advanced Options**.
8. **Role Manager:** OFF. **404 Monitor:** ON. **Redirections:** ON.
9. **Schema Markup:** Schema Type for **Pages: None**. Schema Type for **Posts: Article**. (Your pages get their schema from the JSON-LD files in part E.)

### A6. Rank Math settings after the wizard
**Rank Math → Dashboard → Modules.** Turn **on**: SEO Analysis, Sitemap, Schema (Structured Data), Local SEO, Image SEO, Redirections, 404 Monitor, Instant Indexing, **LLMS Txt** (if your version shows it). Turn **off**: Content AI, WooCommerce, ACF, AMP, bbPress, BuddyPress, Google Web Stories, Podcast, News Sitemap, Video Sitemap (those last ones are Pro anyway).

**Rank Math → Titles & Meta**
- **Global Meta:** Separator `|`. Capitalize titles OFF. Open Graph Thumbnail: your 1200×630 image.
- **Local SEO:**
  - Person or Company: **Company**
  - Name: `B2 Visuals` · Alternate Name: `b² Visuals`
  - Logo: your logo · URL: `https://YOURDOMAIN.co.za`
  - Email: `[EMAIL]` · Phone: `[PHONE]`
  - Address: leave Street empty. Locality `Johannesburg`, Region `Gauteng`, Country `South Africa`. (You go to clients, so you don't need to publish a street address. Match whatever your Google Business Profile shows.)
  - Business Type: Professional Service
  - Opening Hours: your real hours, or leave empty
  - Price Range: leave empty
- **Social Meta:** Facebook Page URL `[FACEBOOK]`. In **Additional Profiles** (one per line): `https://www.instagram.com/b.2.visuals/`, `[YOUTUBE CHANNEL URL]`, `[GOOGLE BUSINESS PROFILE]`.
- **Pages:** Single Page Title `%title% %sep% %sitename%` (you'll override it per page). Robots Meta: Default. Schema: **None**.
- **Media:** Redirect Attachments **ON**.
- **Categories / Tags / Author archives:** Noindex **ON** (you're not blogging).

**Rank Math → General Settings**
- **Breadcrumbs:** Enable **ON**. Separator `›`. Show Homepage Link ON, label `Home`. Show Blog Page OFF. (This also outputs BreadcrumbList schema.)
- **Image SEO:** Add missing ALT attributes ON with `%filename%` (a safety net only; write your own alt text).
- **Links:** Strip Category Base ON. Open External Links in New Tab ON.
- **Edit robots.txt:** paste `build/robots.txt` (part E3).
- **LLMS Txt:** see part E4.

### A7. WP Fastest Cache (Settings → WP Fastest Cache)
Tick: **Cache System**, **Preload** (tick all its sub-options, 4 pages per minute), **Logged-in Users** (don't show cache to logged-in users), **New Post** (clear cache), **Update Post** (clear cache), **Minify HTML**, **Minify CSS**, **Combine CSS**, **Combine JS**, **Gzip**, **Browser Caching**, **Disable Emojis**.
Leave **Mobile** unticked (your site is responsive, one version is right).
Click Submit.

> After you edit anything in Elementor: **Elementor → Tools → Clear Files & Data**, then **WP Fastest Cache → Delete Cache**. If something looks broken after caching (rows don't scroll, lightbox won't open), untick **Combine JS** first.

### A8. Elementor performance settings (free)
**Elementor → Settings**
- **Performance** tab (older versions: *Advanced* or *Features*): CSS Print Method **External File**. **Element Caching: Active**. **Optimized Image Loading: ON**. **Lazy Load Background Images: ON**. **Load Google Fonts Locally: ON** (if shown). Google Fonts: Enable.
- **Features** tab: set **Flexbox Container**, **Grid Container**, **Optimized Markup / Optimized DOM Output**, **Improved Asset Loading**, **Inline Font Icons** to **Active** if they're listed. Load Font Awesome 4 Support: **No**.
- **Advanced:** Switch Editor Loader Method: off. Unfiltered file uploads: off.

### A9. Fluent Forms quick settings
**Fluent Forms → Global Settings**
- Security: turn on **Honeypot**. Optionally add **Cloudflare Turnstile** (free, invisible to visitors).
- Leave Nonce verification off (it can clash with page caching).

### A10. Smash Balloon (Instagram Feed → Settings)
1. Your Instagram must be a **Professional account** (Creator or Business). On the app: Settings → Account type and tools → Switch to professional account. Free, takes a minute. Instagram no longer lets plugins read personal accounts.
2. **Add Source → Connect** → log in → approve.
3. **Customize the feed:**
   - Layout: **Grid** (the CSS turns it into a row)
   - Number of posts: **10** desktop and mobile
   - Columns: 6 (ignored by the CSS, any number is fine)
   - Padding: 0
   - **Header: OFF** · **Load More button: OFF** · **Follow button: OFF** (your row has its own "Follow" link)
   - Image Resolution: Auto
4. Save. Copy the shortcode, e.g. `[instagram-feed feed=1]`.

---

## B. Elementor Site Settings

Open any page with Elementor → top-left ☰ menu (or the Elementor logo) → **Site Settings**.

### B1. Global Colors
Replace the four system colors and add the custom ones exactly:

| Name | Hex | Use |
|---|---|---|
| **Primary** | `#D1AD2A` | Gold (from logo): links, highlights |
| **Secondary** | `#0E4A9E` | Royal-blue glow |
| **Text** | `#F3F1EC` | Off-white body text |
| **Accent** | `#E6DA19` | Yellow (from logo): hover, small highlights |
| Navy 950 | `#050B18` | Page background |
| Navy 900 | `#0A1A33` | Cards, footer, solid header |
| Navy 800 | `#10244A` | Panels |
| Muted | `#A9B4C8` | Secondary text, meta |
| Rust | `#A3472D` | Logo gradient mid |
| Deep Red | `#99282A` | Logo gradient end |
| Logo Grey | `#9EA0A3` | "VISUALS" grey |
| WhatsApp | `#25D366` | WhatsApp button only |

The logo gradient (sampled from your file): **`#E6DA19 → #D1AD2A → #A3472D → #99282A`**. Buttons use the brighter half (`#E6DA19 → #D1AD2A → #C0732C`) so the navy button text stays readable.

### B2. Global Fonts
| Name | Family | Weight | Size (desktop / tablet / mobile) | Line height |
|---|---|---|---|---|
| **Primary** (headings) | Nunito | 800 | n/a | 1.1 |
| **Secondary** | Nunito | 700 | n/a | 1.3 |
| **Text** (body) | Nunito | 400 | 17 / 17 / 16 px | 1.6 |
| **Accent** (buttons) | Nunito | 800 | 17 / 17 / 16 px | 1 |

### B3. Typography (Site Settings → Typography)
- **Body:** Text color `Text`, font `Text` global.
- **Links:** color `Primary`, hover `Accent`.
- **H1:** Nunito 900, **84 / 60 / 44 px**, line height 1, letter spacing −1px, color Text.
- **H2:** Nunito 800, **38 / 30 / 26 px**, line height 1.15.
- **H3:** Nunito 800, **22 / 20 / 19 px**, line height 1.2.
- **H4–H6:** Nunito 800, 18 px.

### B4. Buttons (Site Settings → Buttons)
- Typography: Accent global (Nunito 800, 17px)
- Text color: Navy 950 `#050B18` · Hover text: Navy 950
- Background type: **Gradient**. Color `#E6DA19` location 0, second color `#C0732C` location 100, type Linear, angle 100°. (If your version only offers a solid color, choose Primary `#D1AD2A`. The CSS adds the gradient anyway.)
- Border radius: **999px** all sides (pill)
- Padding: **14px top/bottom, 28px left/right**

### B5. Images
Border radius 12px (cards and stills). Hover: none (the CSS handles motion).

### B6. Layout (Site Settings → Layout)
- Content width: **1280px**
- Widgets space: 16px
- Default container padding: **0** (sections get the gutter from the `b2-section` class)
- Breakpoints: keep defaults (mobile 767, tablet 1024)
- Default page layout: **Elementor Full Width**

### B7. Background (Site Settings → Background)
Background type Classic, color **Navy 950 `#050B18`**. Mobile browser background: `#050B18`.

### B8. Lightbox
Enable lightbox **ON**. Background color `rgba(2,5,12,0.92)`. UI color `#F3F1EC`. UI hover `#E6DA19`. Counter OFF.

### B9. Site Identity
Site name `B2 Visuals`. Description `Video production company in Johannesburg`. Site logo: your logo. Favicon (Site Icon): the 512×512 "b²" mark.

---

## C. Custom CSS (one block) and where every class goes

**Paste the whole of `build/b2-custom.css` into Appearance → Customize → Additional CSS → Publish.** That's the only CSS you need.

To add a class in Elementor: select the widget or container → **Advanced** tab → **CSS Classes** → type the name without the dot. Several classes: separate with a space.

| Class | Add it to | What it does |
|---|---|---|
| `b2-header` | Header template: the outer container | Transparent over the hero, navy on scroll |
| `b2-section` | Every full-width top-level container (except rows and the header) | Side gutter that lines up with the rows |
| `b2-no-hero` | First container on a page that has no hero | Pushes content below the fixed header |
| `b2-hero` | Hero container (home, services, projects) | Left and bottom fade into navy |
| `b2-badge` | Small Heading above the H1 (HTML tag: span) | Gold "FEATURED REEL" label with gradient dash |
| `b2-h1` | The H1 Heading widget | Styles the small kicker line and the gradient word |
| `b2-synopsis` | One-line synopsis Text Editor | Keeps it to a readable width |
| `b2-tags` | Tags Text Editor | Small muted tags; `<strong>` turns yellow |
| `b2-play-btn` | **Video** widget (Image Overlay + Lightbox ON) | Turns it into the white "▶ Play" pill |
| `b2-btn-ghost` | Button widget | See-through pill (secondary button) |
| `b2-btn-light` | Button widget | White pill |
| `b2-chip` | Small Button widgets used as links | Outline chip |
| `b2-row` | Row container holding the cards | Horizontal swipe row, snap, peek on mobile |
| `b2-card` | Each card container (HTML tag **a**) | Rounded 16:9 card, hover zoom on desktop |
| `b2-card b2-card--tall` | Card containers in Social rows | 4:5 portrait card |
| `b2-thumb` | Image widget inside a card | Rounded thumbnail with bottom shade |
| `b2-card-title` | Heading inside a card (H3) | Title over the thumbnail |
| `b2-card-pill` | Optional small Heading inside a card (span) | "370K+ views" / "New" pill |
| `b2-card-meta` | Text Editor inside a card | Meta line under the thumbnail |
| `b2-row-head` | Container holding a row's H2 and "See all" | Puts the link on the right |
| `b2-see-all` | Heading widget used as the "See all ›" link | Gold link |
| `b2-video-card` | **Video** widget used as a testimonial card in a row | Card sizing + hover |
| `b2-insta` | Shortcode widget with the Instagram feed | Turns the feed into a swipe row |
| `b2-panel` | Panel containers / Icon Box widgets | Navy card with blue glow |
| `b2-eyebrow` | Small Heading above an H2 (span) | Gold uppercase label |
| `b2-steps` | Container holding the 4 steps | Numbers the steps |
| `b2-step` | Each step container | Card with a gradient number |
| `b2-quote` | Testimonial widget | Quote card |
| `b2-stat` | Stat container on project pages | Highlight box |
| `b2-stat-number` | Heading in the stat box | Big gradient number |
| `b2-credits` | Credits container on project pages | Credits card |
| `b2-faq` | Accordion widget | FAQ styling |
| `b2-form` | Shortcode/Fluent Forms widget | Dark form fields, gradient submit |
| `b2-cta` | Quote call-to-action container | Navy band with blue glow |
| `b2-footer` | Footer template: the outer container | Footer styling |
| `b2-photo-link` | "Need photos too?" Text/Heading | Gold link |
| `b2-whatsapp` | Button widget in the footer template | Floating round WhatsApp button |
| `b2-fade` | Any container you want to fade in gently | Soft entrance (skipped for reduced-motion users) |
| `b2-placeholder` | Temporary, on any [PLACEHOLDER] text | Shows unfinished text in gold so you can't miss it |

**Two small scripts** live in `build/snippets.html`. Script 1 goes in the header template, script 2 in the footer template (steps D1 and D2).

---

## D. Page-by-page build

### D0. How every page is put together
- Page settings (gear icon, bottom left in Elementor): **Page Layout: Elementor Full Width**. **Hide Title: ON**.
- Every top-level container: **Content Width: Full Width** + class `b2-section` (except rows, which handle their own gutter). Inside, use a **Boxed** inner container (max 1280px) when you want text to stay narrow.
- Vertical spacing between sections: padding **56px top/bottom** desktop, **40px** mobile.
- One **H1** per page (the hero). Section titles are **H2**. Card titles and step titles are **H3**.
- All text goes in **Heading** and **Text Editor** widgets. Never put words inside images.

#### Reusable blocks (build these once, use them everywhere)
Go to **Appearance → Elementor Header & Footer Builder → Add New** (in newer versions: *UAE → Header & Footer Builder*). Type of Template: **Custom Block**. Publish each one, then copy its shortcode from the list, e.g. `[hfe_template id='123']`.

| Custom Block name | Contains | Used on |
|---|---|---|
| `Cards – Music` | Row (`b2-row`) of the three music videos (Video widgets with class `b2-video-card`, Lightbox ON) | Home ("For artists" panel), Music Videos |
| `Cards – Instagram` | Shortcode widget `[instagram-feed feed=1]` with class `b2-insta` | Social Media Content (and Music Videos if you like) |
| `Block – Testimonials` | Quote cards + Google reviews button | Home, all service pages |
| `Block – Quote CTA` | The call-to-action band | Home, About, service pages |

Later, when you have more work to show, add `Cards – Corporate`, `Cards – Testimonials` and `Cards – Social` the same way (see "Later: portfolio pages" at the end of part D).

On a page you add a **Shortcode** widget and paste the block's shortcode. Edit the block once and every page updates. When you add a new video, you add it to the right `Cards – …` block, and it appears everywhere.

#### How to build one card (do it once, then duplicate)
Inside the row container (`b2-row`, Direction **Row**, Wrap **No wrap**, Content Width **Full Width**, padding 0):
1. Add a **Container**. Content Width **Full Width**. Padding 0. Advanced → CSS Classes: `b2-card`. Layout → Additional Options → **HTML Tag: a**, **Link**: the project URL (e.g. `/work/van-west-vuur-en-vlam/`).
2. Inside it, add in this order:
   - **Image** widget: your 1280×720 WebP still. Image Size: Large or Full. Class `b2-thumb`. Link: **None** (the card is already the link).
   - **Heading**: HTML Tag **H3**, class `b2-card-title`. Title: `<small>Van West</small>Vuur En Vlam`.
   - (optional) **Heading**: HTML Tag **span**, class `b2-card-pill`. Title: `370K+ views`.
   - **Text Editor**: class `b2-card-meta`. Text: `<strong>Music Video</strong> · 2022 · 370K+ views`.
3. Right-click the card → **Duplicate**, then change the image, link and text.

**Card copy (paste as is)**

| Card | Link (once project pages exist) | Title (H3) | Pill | Meta | Image alt text |
|---|---|---|---|---|---|
| Vuur En Vlam | `/work/van-west-vuur-en-vlam/` | `<small>Van West</small>Vuur En Vlam` | `370K+ views` | `<strong>Music Video</strong> · 2022 · 370K+ views` | Van West performing in the Vuur En Vlam music video |
| Krake | `/work/van-west-krake/` | `<small>Van West</small>Krake` | none | `<strong>Music Video</strong> · 2023 · Directed by Ben` | Scene from Van West's Krake music video |
| Nog Nie | `/work/jan-mattys-nog-nie/` | `<small>Jan Mattys</small>Nog Nie` | `New` | `<strong>Music Video</strong> · 2026` | Jan Mattys at Greensleeves Medieval Kingdom in the Nog Nie music video |
| Corporate | `/work/[client-slug]-teleprompter-video/` | `<small>[Client]</small>Teleprompter Video` | none | `<strong>Corporate</strong> · Studio, Sunninghill` | Presenter in a green-screen studio in Sunninghill, Johannesburg |

Order: Nog Nie, Krake, Vuur En Vlam (newest first). **For now** (no project pages yet) build these as **Video widgets** with class `b2-video-card` (Image Overlay = your still, Lightbox ON, Lazy Load ON, Privacy Mode ON) so they play in place. The linked-card build above is for later, when each video gets its own page. Only publish real videos.

Write alt text that describes what's on screen. Adjust the examples above to match your actual stills.

---

### D1. Header
**Appearance → Elementor Header & Footer Builder → Add New** → Title `Header` → Type of Template **Header** → Display On **Entire Website** → Publish → **Edit with Elementor**.

First create your menu: **Appearance → Menus** → new menu `Main`, add pages in this order, with these Navigation Labels:
- `Services` (Custom Link, URL `#`), with these **sub-items** (drag them slightly right under Services): `Corporate & Teleprompter` · `Podcasts & Interviews` · `Events & Corporate Functions` · `Training Videos & LMS` · `Testimonial Videos` · `Social Media Content` · `Strategy & Studio Builds` · `Music Videos`
- `Corporate Video` (→ /corporate-teleprompter-videos/)
- `Training & LMS` (→ /training-videos-lms/)
- `About` · `Contact`

The Ultimate Addons Navigation Menu shows sub-items as a dropdown on desktop and a tap-to-open list on mobile. No Work page for now.

Build:
1. **Container**: Full Width, Direction **Row**, Justify **Space Between**, Align **Center**, Gap 24px, Min height 72px, Padding 14px top/bottom. Classes: `b2-header b2-section`. No background (the CSS handles it).
2. Inside:
   - **Site Logo** widget (from Ultimate Addons) or **Image**: your logo, Height **44px** desktop / **38px** mobile (set Width Auto, Height in Style). Link: Home. Alt: `B2 Visuals logo`.
   - **Navigation Menu** widget (Ultimate Addons): Menu `Main`. Layout **Horizontal**. Breakpoint **Tablet** (shows the hamburger below 1024px). Dropdown: Full width. Style: menu text Muted `#A9B4C8`, hover and active Text `#F3F1EC`, Nunito 700 15px. Dropdown background Navy 900, text Text. Hamburger icon color Text, size 26px. Flex grow it (Advanced → Size: Grow).
   - **Button**: `Get a quote` → `/contact/`. Size Small. Responsive tab (Advanced → Responsive): **Hide on Mobile**.
   - **HTML** widget: paste **script 1** from `build/snippets.html`.
3. Publish.

### D2. Footer
Add New → `Footer` → Type **Footer** → Entire Website → Edit with Elementor.

1. **Container**: Full Width, classes `b2-footer b2-section`, padding 48px top / 32px bottom.
2. Inside, a **Grid container**: 4 columns desktop (1.4fr 1fr 1fr 1fr works, or 4 equal), 2 tablet, 1 mobile, gap 28px.
   - **Column 1**
     - Logo image, height 60px, alt `B2 Visuals logo`.
     - Text Editor (this is your NAP, keep it word for word):
       ```html
       <p><strong>B2 Visuals</strong><br>Video production company<br>Johannesburg, Gauteng, South Africa<br>Filming anywhere in South Africa<br><a href="tel:[PHONE]">[PHONE]</a> · <a href="mailto:[EMAIL]">[EMAIL]</a></p>
       ```
     - Text Editor, class `b2-photo-link`: `<a href="[PHOTOGRAPHY SITE URL]" target="_blank" rel="noopener">Need photos too? →</a>`
   - **Column 2**: Heading H3 `Services` (style it small: 14px, uppercase, letter spacing 1.5px). Icon List (no icons), each item linked:
     `Corporate & teleprompter` → /corporate-teleprompter-videos/ · `Podcasts & interviews` → /podcasts-interviews/ · `Events & corporate functions` → /events-corporate-functions/ · `Training videos & LMS` → /training-videos-lms/ · `Testimonial videos` → /testimonial-videos/ · `Social media content` → /social-media-content/ · `Strategy & studio builds` → /strategy-studio-builds/ · `Music videos` → /music-videos/
   - **Column 3**: H3 `Company`. Icon List: `About us` → /about/ · `Get a quote` → /contact/ · `Instagram` → https://www.instagram.com/b.2.visuals/ · `Privacy policy` → /privacy-policy/
   - **Column 4**: H3 `Areas we film`. Text Editor:
     `Johannesburg · Sandton · Randburg<br>Roodepoort · Krugersdorp<br>Midrand · Pretoria<br>Anywhere in South Africa`
3. Bottom row container (Row, Space Between, border-top 1px `rgba(243,241,236,.12)`, padding-top 20px, margin-top 36px):
   - **Copyright** widget (Ultimate Addons): `© [hfe_current_year] B2 Visuals. All rights reserved.`
   - **Social Icons** widget: Instagram `https://www.instagram.com/b.2.visuals/`, YouTube `[YOUTUBE CHANNEL URL]`, Facebook `[FACEBOOK]`. Shape Circle, color Custom: primary Navy 800, secondary Text.
4. **WhatsApp button**: a **Button** widget anywhere in the footer.
   - Text: `Chat on WhatsApp` (hidden visually, read by screen readers)
   - Link: `https://wa.me/[NUMBER]?text=Hi%20B2%20Visuals%2C%20I%27d%20like%20a%20quote.` · Open in new window ON · Add nofollow OFF
   - Icon: Font Awesome Brands → **whatsapp**
   - Class: `b2-whatsapp`
5. **HTML** widget: paste **script 2** from `build/snippets.html` (row arrows).
6. Publish.

---

### D3. Home (corporate-first)
**SEO:** no slug (homepage) · Focus keyword: `video production company Johannesburg` · Secondary: `corporate video production Johannesburg`

The homepage sells a **full-service production company**: a team, eight services, and advice as well as filming. Portfolio stays small for now: one mini row of music videos inside the "For artists" panel.

**1. Hero**: Container, classes `b2-hero b2-section`
- Content Width Full Width. Direction **Column**. Justify **End**. Min Height **88 vh** desktop, **80 vh** tablet, **600 px** mobile. Padding 140px top, 72px bottom.
- Style → Background → **Video**: Video Link = URL of your `b2-showreel-hero.mp4` from the Media Library. Play Once OFF. **Play On Mobile OFF** (phones get the poster, much faster). Background Fallback: your hero poster WebP. Choose a calm, corporate-looking clip for the first seconds (a presenter, a studio, an office), not the music videos.
- Inner Container: Width **760px** (100% on mobile), Direction Column, Gap 18px. Widgets:
  - Heading, HTML tag **span**, class `b2-badge`: `Video production company`
  - Heading, HTML tag **H1**, class `b2-h1`:
    ```html
    <span class="b2-kicker">Corporate video production in Johannesburg</span>Look as established <em>as you are.</em>
    ```
  - Text Editor, class `b2-synopsis` (20px desktop / 17px mobile, color `#D9DEE8`):
    `A full production team for businesses and brands: corporate videos, podcasts, events, training platforms and social content, plus the advice to make it all work. In a studio or at your premises, anywhere in South Africa.`
  - Text Editor, class `b2-tags`:
    `Corporate · Podcasts · Events · Training & LMS · Strategy & Studios`
  - Container, Direction Row, Wrap, Gap 12px:
    - **Button** `Get a quote` → `/contact/`
    - **Video** widget, class `b2-play-btn`: Source YouTube, Link `[SHOWREEL YOUTUBE LINK]`. Image Overlay **ON** (the poster). **Lightbox ON**. Play Icon ON. Lazy Load ON. Privacy Mode ON. (The CSS label says "Play". To make it say "Watch the showreel", change `content:"Play"` in section 5 of the CSS.)
  - *If the Play pill doesn't look right in your Elementor version:* use a normal Button (class `b2-btn-ghost`, text `▶ Watch the showreel`) linking to `#reel`, and put a full-width Video widget (Image Overlay + Lazy Load) with CSS ID `reel` further down the page.

**2. Trust strip + client logos**: Container `b2-section`, padding-top 0.
- **Icon List**, Layout **Inline**, icon fas fa-circle 8px, color Primary, text Muted 15px bold: `The right crew for every job` · `Advice as well as production` · `Anywhere in South Africa`
- Container (Row, wrap, gap 14px, align center): Heading span `b2-eyebrow` `Trusted by` + up to 6 **Image** widgets with client logos (white or grey versions, height 36px, opacity 70%). Alt text = company name. Only add logos you have permission to show. Leave this whole strip out until you have at least three.

**3. What we do**: Container `b2-section`.
- H2 `What we do` · Text (Muted): `Production, advice and platforms. We put together the right team for each job.`
- **Grid** container: 4 columns desktop, 2 tablet, 1 mobile, gap 16px (two rows of four). Eight **card** containers, each class `b2-panel`, **HTML Tag: a** with its link, padding 0, Direction Column. Inside each: Image (1280×720 still, class `b2-thumb`) → Heading span `b2-card-pill` (the label) → Container (padding 4px 22px 24px, gap 10px) with H3 + Text (15px Muted) + Heading span `b2-see-all` (the "Explore" line).

| Label | H3 | Text | Explore line | Link |
|---|---|---|---|---|
| `Most requested` | `Corporate & Teleprompter` | `CEO messages, explainers and presenter-led studio videos, filmed so your people can speak naturally.` | `Corporate videos ›` | /corporate-teleprompter-videos/ |
| `Show` | `Podcasts & Interviews` | `Video podcasts, leadership interviews and panel discussions, with clips for social media.` | `Podcasts & interviews ›` | /podcasts-interviews/ |
| `Live moments` | `Events & Corporate Functions` | `Conferences, launches, award evenings and year-end functions: highlights, full recordings and interviews.` | `Event videos ›` | /events-corporate-functions/ |
| `Learning` | `Training Videos & LMS` | `Training and e-learning videos, and the complete learning platform (LMS) your people log in to.` | `Training & LMS ›` | /training-videos-lms/ |
| `Trust` | `Testimonial Videos` | `Real customers telling their story on camera, for your website, ads and social media.` | `Testimonial videos ›` | /testimonial-videos/ |
| `Visibility` | `Social Media Content` | `A steady flow of short videos for Instagram, TikTok, LinkedIn and Shorts.` | `Social content ›` | /social-media-content/ |
| `Advice` | `Strategy & Studio Builds` | `Video strategy, campaign planning, and help to plan, design and set up your own studio.` | `Strategy & studios ›` | /strategy-studio-builds/ |
| `For artists` | `Music Videos` | `Music videos made for YouTube, Instagram and TikTok, with vertical versions for social.` | `Music videos ›` | /music-videos/ |

Give the first card a gold border (Border: Solid 1px `rgba(209,173,42,.45)`) so it reads as the main service. Use stills that show **crew at work** (several people on set) where you can: it tells visitors you're a team.

**4. What video can do for your business**: Container `b2-section`.
- H2 `What video can do for your business` · Text: `People often decide who to trust before they ever call you. Video helps you make that first impression count.`
- Grid 4 / 2 / 1 columns, gap 16px. Four **Icon Box** widgets, class `b2-panel`, padding 22px, icon Primary 30px, title tag H3, left aligned:
  1. fas fa-shield-alt · `Builds credibility` · `A professional video shows people you're established before they've spoken to you.`
  2. fas fa-comments · `Starts more conversations` · `Video on your website, LinkedIn and in ads gives people a reason to get in touch.`
  3. fas fa-trophy · `Helps you stand out` · `Many businesses still rely on text and stock photos. Video helps people remember you.`
  4. fas fa-graduation-cap · `Makes training easier` · `Record training and onboarding once, and use it with every new hire.`

**5. More than a camera crew**: Container `b2-section`.
- H2 `More than a camera crew` · Text: `Not sure what to make, or how to keep it going? We advise, plan and build, as well as film.`
- Grid 3 columns (1 on mobile), gap 16px. Three containers, class `b2-panel`, padding 28px, Direction Column, gap 10px. Each: Heading span `b2-eyebrow` + H3 (22px) + Text + Heading span `b2-see-all` with link:
  1. `Strategy` · `Campaign & content planning` · `We help you decide what to make, who it's for and where to use it, from a single launch to a year of content.` · `Plan a campaign ›` → /strategy-studio-builds/
  2. `Studios` · `Studio design & build` · `Want to create content in-house? We help you plan, design and set up your own studio, and train your team to use it.` · `Build a studio ›` → /strategy-studio-builds/
  3. `Platforms` · `Training platforms (LMS)` · `We can build your entire training platform: the courses, the videos and the learning management system your people log in to.` · `Build a training platform ›` → /training-videos-lms/

**6. Teleprompter feature**: Container `b2-section`; inner container class `b2-cta` (reuses the navy band), Grid 2 columns (1 on mobile), gap 40px, padding 48px (24px mobile), align center.
- Left: Heading span `b2-badge` `Teleprompter videos` · H2 `No memorising. No awkward takes.` · Text: `Your script scrolls on a screen in front of the camera, at your pace. You look straight at your viewer and speak naturally, and we guide every take.` · Button `b2-btn-ghost` `How teleprompter videos work` → /corporate-teleprompter-videos/
- Right: Image: a still of a presenter in the studio (16:10, radius 14px). Alt: `Presenter recording a teleprompter video in a Johannesburg studio`.

**7. Why work with B2 Visuals**: Container `b2-section`.
- H2 `Why work with B2 Visuals` · Text: `You get a finished video, not a list of things to organise.`
- Grid 4 / 2 / 1, four Icon Boxes (`b2-panel`, H3):
  1. fas fa-users · `The right team for every job` · `Directors, camera crew, sound, editors and producers, put together to suit the size of your project.`
  2. fas fa-lightbulb · `Advice, not just filming` · `We help you plan what to make and how to use it, before anyone presses record.`
  3. fas fa-receipt · `Quotes built around your job` · `Every job is different, so every quote is put together for your project.`
  4. fas fa-map-marker-alt · `Anywhere in SA` · `Based in Johannesburg. At your office, on location, or in a studio in your city.`

**8. How it works**: Container `b2-section`.
- H2 `How it works` · Text (Muted): `Every project is different, but most follow these four steps.`
- Grid container, class `b2-steps`: 4 / 2 / 1 columns, gap 16px. Four containers, class `b2-step`, padding 22px, Direction Column, gap 8px, each with H3 + Text (15px, Muted):
  1. `Share your brief` · `Tell us who the video is for and what it must achieve, by WhatsApp or the quote form.`
  2. `We advise and quote` · `We suggest the best approach and put together a quote for your project.`
  3. `Production` · `Our team plans and runs the shoot and brings what it needs.`
  4. `Delivery` · `You get your finished content in the formats you need, ready to use.`

**9. Testimonials**: Shortcode `Block – Testimonials`. Build that block like this:
- H2 `What our clients say` · Text: `In their own words.`
- Grid 4 / 2 / 1, gap 16px. Four **Testimonial** widgets, class `b2-quote`, padding 24px, Image position Aside, Left aligned. Put business clients first:
  - `[TESTIMONIAL 1]` · `[Name]` · `Marketing Manager · [Company]`
  - `[TESTIMONIAL 2]` · `[Name]` · `CEO · [Company]`
  - `[TESTIMONIAL 3]` · `[Name]` · `HR Manager · [Company]`
  - `[TESTIMONIAL 4]` · `[Name]` · `Artist · [Song title]`
- Container (Row, gap 12px): Button `b2-btn-ghost` `Read our Google reviews` → `[GOOGLE REVIEWS LINK]` (new tab) + Text (Muted 15px): `Real reviews, straight from Google.`
- **No star ratings**, and no review schema for your own testimonials.

> Ask business clients for 2–3 sentences that name a result (more enquiries, a smoother launch, time saved) and one line about how being on camera felt. Get written permission to use their name, photo, company and logo.

**10. For artists** (the only portfolio on the home page): Container `b2-section`; inner container `b2-panel`, Grid 2 columns (1fr 1.4fr; 1 on mobile), gap 28px, padding 32px.
- Left: Heading span `b2-eyebrow` `For artists` · H2 `Music videos that make your release feel big.` · Text: `Big-release look, made for YouTube, Instagram and TikTok, with vertical versions for social media. Our work for Van West passed 370,000 YouTube views.` · Text (italic, Primary): `<p lang="af"><em>Afrikaanse musiek verdien 'n video wat net so hard slaan.</em></p>` · Button `b2-chip` `Music videos` → /music-videos/
- Right: Shortcode `Cards – Music` (the three music videos; see the card table above. While there are no project pages, use **Video widgets with class `b2-video-card`** (Image Overlay + Lightbox) instead of linked cards, so they play in place.)

**11. Areas served**: Container `b2-section`; inner container `b2-panel`, padding 28px.
- H2 (30px): `Video production in Johannesburg and across South Africa`
- Text: `<strong>B2 Visuals</strong> is a video production company in Johannesburg. Our team works across Gauteng and travels anywhere in South Africa: at your office, on location, or in a studio in the city that suits you. <a href="/about/">About us</a>`
- Buttons, class `b2-chip`, no link (or Icon List inline): `Johannesburg` · `Sandton` · `Randburg` · `Roodepoort` · `Krugersdorp` · `Midrand` · `Pretoria` · `Anywhere in South Africa`

**12. Quote CTA**: Shortcode `Block – Quote CTA`. Build that block:
- Container `b2-section`; inner container class `b2-cta`, padding 64px (32px mobile), Direction Column, gap 16px.
- H2: `Ready to look as established as you are?`
- Text (color `#D9DEE8`): `Tell us what you need. Every job is different, so we'll ask a few questions and put together a quote for your project.`
- Buttons: `Get a quote` → /contact/ · `WhatsApp us` (class `b2-btn-ghost`) → `https://wa.me/[NUMBER]?text=Hi%20B2%20Visuals%2C%20I%27d%20like%20a%20quote.`

**13. Schema**: **HTML** widget at the very bottom: paste `build/schema/01-home-localbusiness.html`.

> The "Latest from Instagram" row now lives on the Social Media Content page, not the home page.

---

### D4. Service page template (built here on Music Videos, then copied)
You can build the template on any service page; Corporate is your main one, so feel free to build it first using the D6 copy and this structure. The preview shows the Corporate version.

#### Music Videos
- **Slug:** `music-videos` · **Focus keyword:** `music video production South Africa` · Secondary: `music videographer Gauteng`, `Afrikaans music videos`

**1. Hero** — same build as the home hero (`b2-hero b2-section`), min height **72vh** desktop / 560px mobile. Background: a short music-video loop (same compression rules), or just a still (faster).
- `b2-badge`: `Music videos`
- H1 (`b2-h1`):
  ```html
  <span class="b2-kicker">Music video production in South Africa</span>Your song deserves a <em>big release.</em>
  ```
- `b2-synopsis`: `A music video that looks like a major-label release, holds attention on YouTube, Instagram and TikTok, with vertical versions for Reels, TikTok and Shorts to help you promote it.`
- `b2-tags`: `Afrikaans & English · Any genre · Anywhere in SA · <strong>370K+ views on Vuur En Vlam</strong>`
- Buttons: `b2-play-btn` Video widget → `https://youtu.be/T99gpP8RGJE` · Button `Get a quote` → /contact/

**2. What you get** — `b2-section`
- H2: `What your music video does for you`
- Grid 4 columns (2 tablet, 1 mobile), gap 16px. Four **Icon Box** widgets, class `b2-panel`, padding 24px, icon color Primary, title tag **H3**:
  1. Icon: fas fa-star · `Looks like a bigger budget` — `Fans judge a release in the first few seconds. Yours looks like it came from a label, even when it didn't.`
  2. Icon: fas fa-mobile-alt · `Made for every screen` — `Shot and edited to grab attention on YouTube, and still hit hard on a phone.`
  3. Icon: fas fa-layer-group · `More content from one shoot` — `Vertical versions for Reels, TikTok and Shorts, to help you promote before and after release day.`
  4. Icon: fas fa-receipt · `A quote built around your idea` — `Every song is different, so every quote is put together for your project.`
- Text Editor (italic, Primary): `<p lang="af"><em>Afrikaanse musiek verdien 'n video wat net so hard slaan.</em></p>`

**3. The work** — row head H2 `Music videos we've made` + Shortcode `Cards – Music`.
Below it, Text Editor (`b2-section`, max width 720px):
`Looking for a music videographer in Gauteng? Our founder Ben Badenhorst shot and edited Van West's Vuur En Vlam, which passed 370,000 views on YouTube. The band came back for their next release, Krake, with Ben directing. In 2026 our team filmed and edited Jan Mattys' Nog Nie at Greensleeves Medieval Kingdom.`

**4. How it works** — H2 `How your music video comes together` + `b2-steps` grid:
1. `Send your song` — `Share the track, your release date and any ideas. Rough ideas are fine.`
2. `Plan and quote` — `We suggest a concept, a location or studio, and put together a quote for your project.`
3. `Shoot day` — `Our crew runs the shoot. You perform.`
4. `Release` — `You get your video and, if you need them, vertical versions for social media.`

**5. Price** — `b2-section`; inner container `b2-panel`, padding 32px.
- H2: `What does a music video cost?`
- Text: `Every music video is quoted on its own, because every song and idea is different. Where you film, whether you need a studio, the size of the crew and travel all shape the price.`
- Button: `Get your quote` → /contact/

**6. Testimonials** — Shortcode `Block – Testimonials` (or a single Testimonial widget with your best artist quote).

**7. FAQ** — `b2-section`, inner Boxed container max 860px.
- H2: `Music video questions`
- **Accordion** widget, class `b2-faq`. Title HTML tag **H3**. First item open: no (all closed). If your Accordion has an **FAQ Schema** switch, leave it **OFF** (you paste the schema yourself in step 9; two copies would clash). Items (question = title, answer = content):

**Q: How much does a music video cost in South Africa?**  
A: Every music video is quoted on its own, because every song and idea is different. The main things that shape the price are where you film, whether you need a studio, the size of the crew and travel. Send your song, your idea and your city for a quote.

**Q: How long does a music video take?**  
A: It depends on the idea and the shoot. Tell us your release date when you ask for a quote, and we'll plan the timeline with you from there.

**Q: Do you travel outside Johannesburg?**  
A: Yes. B2 Visuals is based in Johannesburg and films anywhere in South Africa. Travel is part of your quote.

**Q: Can you book a studio for us?**  
A: Yes. If your video needs a studio, we can arrange one in the city that suits you. Not sure if you need one? Just say so in your email and we'll advise you.

**Q: Do you make Afrikaans music videos?**  
A: Yes. Afrikaans music videos are a big part of our work, including Van West's "Vuur En Vlam", which has passed 370,000 views on YouTube. We film for artists in any language and any genre.


**8. Also useful** — Text Editor:
`Promoting a release? Pair your video with <a href="/social-media-content/">social media content</a> for the weeks around release day. Running a business too? See <a href="/corporate-teleprompter-videos/">corporate videos</a>.`
Then Shortcode `Block – Quote CTA`.

**9. Schema** — HTML widget: paste `build/schema/02-service-music-videos.html` **and** the three music VideoObject files (`04-video-*.html`), since those videos are embedded on this page.

**Save it as a template:** click the ▲ arrow next to **Publish/Update** → **Save as Template** → name `Service page`. You'll insert it into the other three service pages and change the words.

---

### D5. Later: portfolio pages (skip for now)
You decided to lead with the company and keep the portfolio small, so **don't build project pages or a Work page yet**. When you have 6+ strong videos, come back to this section: it gives you a streaming-style title page per video, built from one saved template, with its own VideoObject schema. Until then the videos play in lightboxes on the service pages.

#### Project page template (build on Vuur En Vlam, then reuse)
Create the parent page first: **Pages → Add New → `Work`** (slug `work`), publish (you'll build it in D7).
Then **Pages → Add New → `Van West – Vuur En Vlam`**. In the right sidebar, **Page Attributes → Parent: Work**. Slug: `van-west-vuur-en-vlam`. URL becomes `/work/van-west-vuur-en-vlam/`.

**1. Hero** — `b2-hero b2-section`, min height **80vh** desktop / 600px mobile, Justify End, padding 140/64. Background: **Classic image** (1920×1080 still, not video: keeps the page fast), position Center Center, size Cover.
- **Shortcode** widget: `[rank_math_breadcrumb]` (14px, Muted; links Muted, separator Primary)
- H1 (`b2-h1`):
  ```html
  <span class="b2-kicker">Van West · Music Video</span>Vuur En Vlam
  ```
- `b2-tags`: `2022 · Music Video · Afrikaans Pop · <strong>370K+ views</strong>`
- `b2-synopsis`: `A song about fire needed a video with the same heat. Fans watched it, then watched it again.`
- Buttons: Video widget `b2-play-btn` → `https://youtu.be/T99gpP8RGJE` (Lightbox ON) · Button `b2-btn-ghost`: `Get a quote for your release` → /contact/

**2. Story + credits** — `b2-section`, Grid 2 columns (1.5fr 1fr; 1 column on mobile), gap 40px.
- *Left container* (Direction Column, gap 22px):
  - H2: `The story behind the video`
  - H3 (Primary color): `What Van West wanted`
    Text: `A video as bold as the song. Something fans would play more than once, share with friends, and remember the next time the track came on the radio.`
  - H3: `What the video did`
    Text: `Vuur En Vlam passed 370,000 views on YouTube. That's 370,000 chances for a new fan to find Van West, and a video the band can point to every time they pitch a show.`
  - Container `b2-stat` (Row, gap 14px, padding 20px 24px, align baseline): Heading `b2-stat-number` (48px) `370,000+` · Text `YouTube views and counting`
  - H3: `Why it worked`
    Text: `Every shot was made to look great on a big screen and still read on a phone. The edit keeps the energy up from the first beat, so viewers stay to the end.`
- *Right container*, class `b2-credits`, padding 24px:
  - Heading H2 (15px, uppercase, letter spacing 1.8px): `Credits`
  - Text Editor (switch to the **Code/Text** tab and paste):
    ```html
    <dl>
      <dt>Artist</dt><dd>Van West</dd>
      <dt>Director</dt><dd>Jannes Erasmus</dd>
      <dt>Cinematography &amp; edit</dt><dd>Ben Badenhorst</dd>
      <dt>Production</dt><dd>B2 Visuals</dd>
      <dt>Year</dt><dd>2022</dd>
    </dl>
    ```
  - Three Buttons, class `b2-chip`, no link: `Music video` · `Afrikaans pop` · `Performance`

**3. Watch it** — `b2-section`. H2 `Watch Vuur En Vlam`. **Video** widget: YouTube `https://youtu.be/T99gpP8RGJE`, Image Overlay ON (your still), Lazy Load ON, Privacy Mode ON, Lightbox OFF, border radius 12px.
*(Google indexes videos it can see embedded on the page, so keep this even though the hero has a Play button.)*

**4. More Like This** — row head H2 `More Like This` + Shortcode `Cards – Music`.

**5. CTA** — `b2-section` + inner `b2-cta`:
- H2: `Want this kind of reach for your release?`
- Text: `Send your song and your release date, and we'll put together a quote for your project.`
- Buttons: `Get a quote` → /contact/ · `WhatsApp us` (`b2-btn-ghost`) → wa.me link

**6. Schema** — HTML widget: paste `build/schema/04-video-van-west-vuur-en-vlam.html`.

**Save as template** → name `Project page`.

**To add any new project:** Pages → Add New → title → Parent **Work** → slug → Edit with Elementor → folder icon → **My Templates → Project page → Insert** → change images, text, links and the schema. Then add its card to the right `Cards – …` block.

#### The other project pages (copy to paste)

**Van West – Krake** · slug `van-west-krake`
- H1: `<span class="b2-kicker">Van West · Music Video</span>Krake`
- Tags: `2023 · Music Video · Afrikaans · <strong>Directed by Ben Badenhorst</strong>`
- Synopsis: `Van West came back for their next release. This time Ben directed.`
- What Van West wanted: `After Vuur En Vlam, the band wanted their next video to raise the bar again. [CONFIRM: one line on the idea or feeling of Krake.]`
- What the video did: `[CONFIRM: a result, e.g. YouTube views, radio or playlist adds, a sold-out launch.]`
- Third block, H3 `Why it matters to you`: `Artists come back when the first video works. Van West did.`
- Stat box: remove it until you have a number.
- Credits: Artist Van West · Director Ben Badenhorst · Production B2 Visuals · Year 2023
- Chips: `Music video` · `Afrikaans`
- Watch H2: `Watch Krake` · Video: `https://youtu.be/t8Ipkj02IqM`
- CTA H2: `Ready for a video your fans replay?` · Text: `Send your song and your release date, and we'll put together a quote.`
- Schema: `04-video-van-west-krake.html`

**Jan Mattys – Nog Nie** · slug `jan-mattys-nog-nie`
- H1: `<span class="b2-kicker">Jan Mattys · Music Video</span>Nog Nie`
- Tags: `2026 · Music Video · Afrikaans · <strong>Greensleeves Medieval Kingdom</strong>`
- Synopsis: `A whole medieval world as the set. The kind of backdrop most music videos can't afford to build.`
- What Jan Mattys wanted: `A video that looks nothing like the rest of his feed. [CONFIRM: one line on the song's idea.]`
- H3 `How we got there`: `We found a location that already looks like a film set: Greensleeves Medieval Kingdom. A big look, without a set-building budget.`
- What the video did: `[CONFIRM: a result: views, shares, bookings.]`
- Credits: Artist Jan Mattys · Filmed & edited by Ben Badenhorst · Location Greensleeves Medieval Kingdom · Production B2 Visuals · Year 2026
- Chips: `Music video` · `Afrikaans` · `Location shoot`
- Watch H2: `Watch Nog Nie` · Video: `https://youtu.be/aSi14iEmq3Q`
- CTA H2: `Have a location in mind? Or need one found?` · Text: `Tell us the feeling you're after. We'll suggest places that fit your budget.`
- Schema: `04-video-jan-mattys-nog-nie.html`

**[CLIENT] – Teleprompter Video** · slug `[client-name]-teleprompter-video`
- H1: `<span class="b2-kicker">[CLIENT] · Corporate Video</span>Teleprompter Video`
- Tags: `Corporate · Teleprompter · <strong>Green-screen studio, Sunninghill</strong>`
- Synopsis: `A presenter-led video filmed in a green-screen studio in Sunninghill. Confident on camera, no lines to memorise.`
- H3 `What [CLIENT] wanted`: `[CONFIRM: e.g. A clear message from leadership that looks as professional as the company is.]`
- H3 `How we made it easy`: `The presenter read from a teleprompter, so they spoke naturally without memorising a word. We booked the studio, so all they had to do was arrive.`
- H3 `What the video did`: `[CONFIRM: a result, e.g. used in onboarding, on the website, in pitches.]`
- Credits: Client [CLIENT] · Studio Green-screen studio, Sunninghill · Production B2 Visuals · Year [YEAR]
- Chips: `Corporate video` · `Teleprompter` · `Studio`
- More Like This: Shortcode `Cards – Corporate`
- CTA H2: `Need your team to look this good on camera?` · Text: `Tell us what the video is for. You'll get a quote with the studio included.`
- Schema: `04-video-corporate-teleprompter.html` (fill in once you have the link)

---

### D6. The other service pages
Pages → Add New → Edit with Elementor → **My Templates → Service page → Insert**. Replace the words below, swap the FAQ items and the schema file. Every page uses the same sections: Hero → What you get (4 Icon Boxes) → an optional extra section → How it works (4 steps) → Price (3 factors) → Testimonials block → FAQ → Also useful links → Quote CTA → Schema.

**Price section (same on every page, change the three factors):**
- H2 `What does [service] cost?`
- Text: `Every project is quoted on its own, because every job is different. These are the main things that shape the price. Tell us about your project and we'll put together a quote.`
- Three numbered items (Icon List with fas fa-circle, or 3 small `b2-step` containers)
- Button `Get your quote` → /contact/

**How it works, steps 1 and 4 (same on every page):**
1. `Share your brief` — `Tell us what you need and who it's for.`
4. `Delivery` — `You get your finished content in the formats you need.`

#### Corporate & Teleprompter Videos (your main service: build this one first if you like)
- **Slug:** `corporate-teleprompter-videos` · **Focus keyword:** `corporate video production Johannesburg` · Secondary: `teleprompter video production`
- `b2-badge`: `Corporate & teleprompter`
- H1:
  ```html
  <span class="b2-kicker">Corporate video production in Johannesburg</span>Clear message. <em>Confident delivery.</em>
  ```
- Synopsis: `CEO messages, training videos, explainers and presenter-led studio videos. Filmed with a teleprompter, so your people can speak naturally without memorising a line.`
- Tags: `Teleprompter · Studio or on-site · <strong>Johannesburg & all of SA</strong>`
- Hero buttons: `Get a quote` → /contact/ · `b2-play-btn` Video widget with an example (or skip until you have one you can share)
- **What you get** H2: `What a professional video does for your business`
  1. fas fa-shield-alt · `Builds credibility` — `A polished video shows people you're established before they've spoken to you.`
  2. fas fa-user-tie · `Helps your team look confident` — `With a teleprompter, presenters can look straight into the lens and speak naturally, without memorising.`
  3. fas fa-trophy · `Helps you stand out` — `Many businesses still rely on text and stock photos. Video helps people remember you.`
  4. fas fa-share-alt · `One shoot, many uses` — `Use it on your website, on LinkedIn, in onboarding, in pitches and in email.`
- **Extra section**, inner container `b2-cta`, Grid 2 columns:
  - Left: H2 `What is a teleprompter video?` · Text: `A teleprompter video is a video where the presenter reads their script from a screen in front of the camera, so they look straight at the viewer without memorising a word. It's how CEO messages, training videos and explainers end up sounding natural and confident.`
  - Right: Icon List (check icons): `CEO & leadership messages` · `Training & onboarding videos` · `Product & service explainers` · `Presenter-led studio videos, incl. green screen`
- **How it works** H2 `How your corporate video comes together`, steps 2–3:
  2. `Script and plan` — `Send your key points. We can help shape them into a script, and arrange the studio or plan your office shoot.`
  3. `Shoot day` — `You read from the teleprompter and our crew guides each take.`
- **Price** factors: `Where you film` · `Whether you need a studio` · `Crew size and number of videos`
- **Example (later):** when the [CLIENT] video is approved for public use, add H2 `See an example` + one Video widget (Image Overlay, Lazy Load) + text `A presenter-led teleprompter video we filmed for [CLIENT] in a green-screen studio in Sunninghill.`
- **FAQ** H2: `Corporate video questions`

**Q: What is a teleprompter video?**  
A: A teleprompter video is a video where the presenter reads their script from a screen in front of the camera, so they can look straight at the viewer without memorising a word. It is a practical way to make CEO messages, training videos and explainers that sound natural.

**Q: Do I have to memorise my lines?**  
A: No. Your script scrolls on the teleprompter at your speaking pace, and our team guides you through each take. If you'd rather not use a script, we can also film it as a relaxed interview.

**Q: Can you film at our office?**  
A: Yes. We film at offices, on location and in studios. We'll suggest what suits your message, your space and your budget.

**Q: Can you book a studio for us?**  
A: Yes. We can arrange a studio in the city that suits you, including green-screen studios. If you film often, we can also advise you on setting up a studio of your own.

**Q: How much does a corporate video cost in Johannesburg?**  
A: Every corporate video is quoted on its own, because every job is different. The main things that shape the price are the location, whether you need a studio, the size of the crew and how many videos you film in one session. Send your brief and we'll put together a quote for your project.

**Q: How long does a corporate video take?**  
A: It depends on the scope of the project. Tell us about your launch, event or campaign date when you request a quote, and we'll plan the timeline with you from there.


- **Also useful:** `Filming often? We can help you <a href="/strategy-studio-builds/">build your own studio</a>. Training staff? See <a href="/training-videos-lms/">training videos & LMS</a>. Want customers to vouch for you? See <a href="/testimonial-videos/">testimonial videos</a>.`
- CTA H2 (edit on this page): `Need your team to look this good on camera?` · Text: `Tell us what the video is for. We'll suggest an approach and put together a quote.`
- Schema: `02-service-corporate-teleprompter-videos.html`

#### Podcasts & Interviews
- **Slug:** `podcasts-interviews` · **Focus keyword:** `podcast production Johannesburg` · Secondary: `video podcast`, `corporate interview videos`
- `b2-badge`: `Podcasts & interviews`
- H1:
  ```html
  <span class="b2-kicker">Podcast and interview production in Johannesburg</span>Your expertise, <em>on show.</em>
  ```
- Synopsis: `Video podcasts, leadership interviews and panel discussions that show what your business knows. Planned, filmed and edited by our team, with short clips for social media.`
- Tags: `Video podcasts · Interviews · Panels · <strong>Studio or on-site</strong>`
- **What you get** H2: `What a podcast or interview series can do for you`
  1. fas fa-microphone · `Builds authority` — `A regular show positions your people as the experts in your field.`
  2. fas fa-cut · `Many clips from one recording` — `Each episode can be cut into short clips for LinkedIn, Instagram and YouTube Shorts.`
  3. fas fa-handshake · `Opens doors` — `Inviting clients, partners and industry voices onto your show builds relationships.`
  4. fas fa-play-circle · `Watch or listen` — `Filmed for YouTube, with audio for podcast platforms.`
- **Extra section** H2 `What we film`: Icon List: `Video podcasts (single episodes or full series)` · `Leadership and expert interviews` · `Panel discussions and roundtables` · `Client and partner conversations` · `Vox pops and on-the-street interviews`
- **How it works** H2 `How your show comes together`, steps 2–3:
  2. `Plan the show` — `We can help with the format, episode ideas and the look of the set.`
  3. `Record` — `Our crew records at your premises, on location or in a studio.`
- **Price** factors: `Number of episodes` · `Location and set-up` · `Editing and clips`
- **FAQ** H2: `Podcast and interview questions`

**Q: What is a video podcast?**  
A: A video podcast is a podcast that is filmed as well as recorded, so it can be watched on YouTube and clipped for social media as well as heard on audio platforms. It gives your business or brand a regular show that builds authority and trust.

**Q: Can you film interviews as well as podcasts?**  
A: Yes. We film one-on-one interviews, panel discussions, expert Q&As and leadership conversations, at your premises, on location or in a studio.

**Q: Do you help plan the podcast?**  
A: Yes. We can help with the format, episode ideas, the look of the set and how to turn each episode into short clips for social media.

**Q: How much does podcast production cost?**  
A: Podcast production is quoted per project, because every show is different. The number of episodes, the location, the set-up and the editing you need all shape the price. Tell us about your show and we'll quote it.


- **Also useful:** `Want a permanent podcast set? See <a href="/strategy-studio-builds/">studio builds</a>. Turning episodes into posts? See <a href="/social-media-content/">social media content</a>.`
- Schema: `02-service-podcasts-interviews.html`

#### Events & Corporate Functions
- **Slug:** `events-corporate-functions` · **Focus keyword:** `corporate event videography Johannesburg`
- `b2-badge`: `Events & corporate functions`
- H1:
  ```html
  <span class="b2-kicker">Corporate event videography in Johannesburg</span>Make the moment <em>last.</em>
  ```
- Synopsis: `Conferences, product launches, award evenings and year-end functions, filmed by our crew so you can share the highlights and reuse the content long after the day.`
- Tags: `Conferences · Launches · Awards · <strong>Anywhere in SA</strong>`
- **What you get** H2: `What event video can do for you`
  1. fas fa-star · `Shows what you're about` — `A highlights video shows clients and future staff what your company is like.`
  2. fas fa-redo · `Reuse your speakers` — `Keynotes and panels can become content for your website, LinkedIn and internal comms.`
  3. fas fa-users · `Includes people who couldn't attend` — `Share full recordings with staff and clients who weren't there.`
  4. fas fa-bullhorn · `Promotes your next event` — `This year's highlights help sell next year's tickets and sponsorships.`
- **Extra section** H2 `Events we film`: Icon List: `Conferences and summits` · `Product and brand launches` · `Award evenings and gala dinners` · `Year-end and company functions` · `Team-building days` · `Interviews with guests and speakers on the day`
- **How it works** H2 `How we film your event`, steps 2–3:
  2. `Plan the day` — `We look at your programme and agree what to capture, from speeches to interviews.`
  3. `On the day` — `Our crew films discreetly, so your guests can enjoy the event.`
- **Price** factors: `Length of the event` · `Location and crew size` · `The edits you need`
- **FAQ** H2: `Event videography questions`

**Q: What kind of events do you film?**  
A: We film corporate functions, conferences, product launches, award evenings, year-end functions, team-building days and company celebrations, anywhere in South Africa.

**Q: What do we get after the event?**  
A: That depends on what you need. Common options are a short highlights video, full-length recordings of talks, interviews with guests and speakers, and short clips for social media. We'll suggest a mix that suits your goals.

**Q: Can you film speeches and presentations in full?**  
A: Yes. We can record keynote speeches, panel discussions and presentations in full, and also cut them into shorter clips.

**Q: How much does event videography cost?**  
A: Event videography is quoted per event, because every event is different. The length of the event, the location, the size of the crew and the edits you need shape the price. Send us your event details for a quote.


- **Also useful:** `Want interviews with your speakers? See <a href="/podcasts-interviews/">podcasts & interviews</a>. Need clips during the event? See <a href="/social-media-content/">social media content</a>.`
- Schema: `02-service-events-corporate-functions.html`

#### Training Videos & LMS
- **Slug:** `training-videos-lms` · **Focus keyword:** `training video production and LMS` · Secondary: `e-learning video production`, `learning management system South Africa`
- `b2-badge`: `Training videos & LMS`
- H1:
  ```html
  <span class="b2-kicker">Training video production and LMS development</span>Train your people. <em>Any time, anywhere.</em>
  ```
- Synopsis: `Training and e-learning videos, and the complete learning platform (LMS) your staff or customers log in to. We can plan it, film it and build it, or help with just one part.`
- Tags: `Training videos · E-learning · <strong>LMS builds</strong>`
- **What you get** H2: `What a training platform can do for your business`
  1. fas fa-check-double · `Consistent training` — `Everyone learns the same thing, the same way, whoever they report to.`
  2. fas fa-clock · `Available any time` — `Staff can learn at their own pace, on their phone or computer.`
  3. fas fa-chart-bar · `Track progress` — `See who has completed which course, and where people need more help.`
  4. fas fa-user-plus · `Easier onboarding` — `New hires can start learning from day one.`
- **Extra section** H2 `What we can do for you`: three `b2-panel` containers:
  1. H3 `Plan your courses` · `We help you turn what your experts know into clear, structured courses.`
  2. H3 `Film the videos` · `Presenter-led, screen-based or on-the-job training videos, filmed and edited by our team.`
  3. H3 `Build the platform` · `We can build and set up the learning management system (LMS) your people log in to, with courses, quizzes and progress tracking.`
- **How it works** H2 `How your training project comes together`, steps 2–3:
  2. `Plan` — `We map out the courses, the videos and the platform features you need.`
  3. `Produce and build` — `Our team films the videos and builds or sets up the platform.`
- **Price** factors: `Number of courses and videos` · `Platform features` · `Who will manage the platform`
- **FAQ** H2: `Training and LMS questions`

**Q: What is an LMS?**  
A: An LMS (learning management system) is an online platform where your staff or customers log in to take courses, watch training videos, complete quizzes and track their progress. It keeps your training in one place and makes it available any time.

**Q: Can you build the whole training platform for us?**  
A: Yes. We can plan your courses, film and edit the training videos, and build and set up the learning management system your people log in to. Or we can help with just one part, depending on what you already have.

**Q: Can you film training videos for a platform we already use?**  
A: Yes. We can produce training and e-learning videos in the formats your existing platform needs.

**Q: How much does a training platform cost?**  
A: Every training project is different, so we quote each one on its own. The number of courses and videos, the platform features you need and who will manage it all shape the price. Tell us about your training goals and we'll put together a proposal.


- **Also useful:** `Need a presenter-led video for a course? See <a href="/corporate-teleprompter-videos/">corporate & teleprompter videos</a>. Want to film training in-house? See <a href="/strategy-studio-builds/">studio builds</a>.`
- CTA H2 (edit on this page): `Ready to build your training platform?` · Text: `Tell us what your people need to learn. We'll suggest an approach and put together a proposal.`
- Schema: `02-service-training-videos-lms.html`

#### Testimonial Videos
- **Slug:** `testimonial-videos` · **Focus keyword:** `testimonial video production`
- `b2-badge`: `Testimonial videos`
- H1:
  ```html
  <span class="b2-kicker">Testimonial video production in Johannesburg</span>Let your clients <em>tell your story.</em>
  ```
- Synopsis: `Real customers telling their story on camera. People tend to trust other customers more than adverts, so testimonial videos can help prospects decide.`
- Tags: `Websites · Ads · Social media · <strong>Anywhere in SA</strong>`
- **What you get** H2: `Why testimonial videos work`
  1. fas fa-comments · `Borrowed trust` — `People believe other customers. A real story on camera can do what a sales pitch can't.`
  2. fas fa-user-check · `Prospects see themselves` — `When prospects see someone like them, it's easier to picture working with you.`
  3. fas fa-bullhorn · `Ads that feel real` — `Real faces and real words stand out in a feed full of polished adverts.`
  4. fas fa-film · `Content for months` — `One interview can become a website video, ad cuts and social clips.`
- **How it works** H2 `How your testimonial video comes together`, steps 2–3:
  2. `Choose and plan` — `We help you pick the right customers, prepare easy questions and arrange the location.`
  3. `A relaxed conversation` — `No scripts. Your customers talk, our crew guides.`
- **Price** factors: `Number of customers` · `Where they are` · `The edits you need`
- **FAQ** H2: `Testimonial video questions`

**Q: What is a testimonial video?**  
A: A testimonial video is a short video of a real customer explaining, in their own words, the problem they had and how your business helped. People tend to trust other customers more than adverts, so testimonial videos can help prospects decide.

**Q: Who should we film?**  
A: Film happy customers whose story matches the clients you want more of. One clear story from the right customer often works better than several general ones. We can help you choose and prepare them.

**Q: What if our customers are nervous on camera?**  
A: That's normal, and we plan for it. There's no script to learn: we ask easy questions and have a conversation, which helps people sound like themselves. Then we edit it into a short, clear story.

**Q: Where can we use testimonial videos?**  
A: You can use testimonial videos on your website, in online ads, on Instagram, LinkedIn and TikTok, in sales emails and in proposals. We can deliver versions shaped for each place, including vertical versions.

**Q: How much does a testimonial video cost?**  
A: Every testimonial project is quoted on its own. The number of customers, where they are and how many edits you need all shape the price. Send your brief for a quote.


- **Also useful:** `Pair testimonials with a <a href="/corporate-teleprompter-videos/">corporate video</a> from your leadership, or turn them into <a href="/social-media-content/">social media content</a>.`
- Schema: `02-service-testimonial-videos.html`

#### Social Media Content
- **Slug:** `social-media-content` · **Focus keyword:** `social media content creation Johannesburg`
- `b2-badge`: `Social media content`
- H1:
  ```html
  <span class="b2-kicker">Social media content creation in Johannesburg</span>Stay visible. <em>Stay consistent.</em>
  ```
- Synopsis: `A steady flow of short videos for your brand, planned, filmed and edited by our team, to help you stay visible and look professional.`
- Tags: `Reels · TikTok · Shorts · <strong>LinkedIn</strong>`
- **What you get** H2: `What consistent content can do for you`
  1. fas fa-eye · `Keeps you top of mind` — `Brands that show up regularly are easier to remember when people are ready to buy.`
  2. fas fa-gem · `Looks the part` — `Content that looks as good as your work does.`
  3. fas fa-users · `Grows your audience` — `Videos made to be watched and shared can bring new people to your page.`
  4. fas fa-calendar-check · `Fills your calendar` — `One shoot session can fill weeks of posts.`
- Text under the panels: `Musicians: build up to your release with teasers and behind-the-scenes clips. Pair it with a <a href="/music-videos/">music video</a>.`
- **Latest from Instagram**: row head (H2 `Latest from Instagram`, sub `Updates itself every time we post.`, see-all `Follow @b.2.visuals ›`) + Shortcode `Cards – Instagram`
- **How it works** H2 `How your content comes together`, steps 2–3:
  2. `Plan` — `We help you plan the ideas and the content calendar around your goals.`
  3. `Shoot` — `Our crew films a batch of content in one session.`
- **Price** factors: `Number of videos` · `Where we film` · `Whether you need a studio`
- **FAQ** H2: `Social media content questions`

**Q: What does social media content creation include?**  
A: Social media content creation means planning, filming and editing short videos made for Instagram, TikTok, Facebook, LinkedIn and YouTube Shorts. We can also help you plan the campaign and content calendar around them.

**Q: How many videos do we get each month?**  
A: That depends on your goals and budget. Many brands film a batch of short videos in one session and post them over several weeks. We'll suggest an approach that fits.

**Q: Do you create social content for musicians too?**  
A: Yes. Artists use social content to build up to a release and keep it going afterwards: teasers, behind-the-scenes clips and performance cuts for Reels, TikTok and Shorts.

**Q: How much does social media content cost in Johannesburg?**  
A: Every social content project is quoted on its own. How many videos you need, where we film and whether you need a studio all shape the price. Send us your goals for a quote.


- **Also useful:** `Need a bigger plan? See <a href="/strategy-studio-builds/">strategy & campaign planning</a>. Filming every week? Consider <a href="/strategy-studio-builds/">your own studio</a>.`
- Schema: `02-service-social-media-content.html`

#### Strategy & Studio Builds
- **Slug:** `strategy-studio-builds` · **Focus keyword:** `video marketing strategy and studio build` · Secondary: `in-house studio setup`, `marketing campaign planning`
- `b2-badge`: `Strategy & studio builds`
- H1:
  ```html
  <span class="b2-kicker">Video strategy, campaigns and studio builds</span>Advice that makes your video <em>work harder.</em>
  ```
- Synopsis: `We help you plan what to make, where to use it and how to keep it going, and we can help you build your own studio so your team can create content in-house.`
- Tags: `Strategy · Campaigns · <strong>Studio builds</strong>`
- **What you get** H2: `How we can help`
  1. fas fa-compass · `Video strategy` — `Decide what content to make, who it's for and how it fits your business goals.`
  2. fas fa-bullhorn · `Campaign planning` — `Plan a campaign from the idea to the content calendar, then produce it with our team.`
  3. fas fa-video · `Studio design & build` — `Plan, design and set up an in-house studio for podcasts, presenter videos or content creation.`
  4. fas fa-chalkboard-teacher · `Team training` — `Help your people use the studio and create content with confidence.`
- **Extra section** H2 `Who it's for`: Text: `Marketing teams that want a plan before they spend, businesses that film often enough to justify their own studio, and companies that want to create content in-house with support from a production team.`
- **How it works** H2 `How we work together`, steps 2–3:
  2. `Understand` — `We learn about your goals, your audience and what you already have.`
  3. `Plan and build` — `We put together a plan, and if you want, we help build and set up your studio.`
- **Price** factors: `Scope of the advice` · `Size of the studio` · `Training and support`
- **FAQ** H2: `Strategy and studio questions`

**Q: Do you only film, or do you also give advice?**  
A: We also advise. We help businesses plan video strategies and marketing campaigns, decide what content to make and where to use it, and set up in-house studios. You can use our advice on its own or together with our production team.

**Q: Can you help us build our own studio?**  
A: Yes. We help you plan, design and set up an in-house studio for podcasts, presenter videos or content creation, so your team can create content whenever they need to. We can also train your team to use it.

**Q: Can you plan a marketing campaign around video?**  
A: Yes. We can help you plan a campaign from the idea to the content calendar, decide which videos to make for which platforms, and then produce them.

**Q: How do you charge for advice and studio builds?**  
A: Advice and studio projects are quoted per project, because every business is different. Tell us what you want to achieve and we'll suggest a scope and a quote.


- **Also useful:** `Ready to film? See <a href="/corporate-teleprompter-videos/">corporate videos</a>, <a href="/podcasts-interviews/">podcasts</a> and <a href="/social-media-content/">social media content</a>.`
- CTA H2 (edit on this page): `Let's plan what's next.` · Text: `Tell us what you want to achieve. We'll suggest a scope and put together a quote.`
- Schema: `02-service-strategy-studio-builds.html`

**The Music Videos page (D4)** uses the same template. It's your artist-facing page, linked from the menu and the "For artists" panel.

### D7. Later: Work page (`/work/`, skip for now)
- **Slug:** `work` · **Focus keyword:** `music video and corporate video portfolio`
- **Hero** (`b2-hero b2-section`, min height 56vh, background still or the hero loop):
  - `b2-badge`: `Our work`
  - H1: `<span class="b2-kicker">B2 Visuals portfolio</span>Press <em>play.</em>`
  - Synopsis: `Music videos, corporate and teleprompter videos, client testimonials and social content, filmed across South Africa.`
  - Tags: `<strong>370K+ views on Vuur En Vlam</strong> · Afrikaans & English · Studio & location`
- **All six rows** exactly as on the home page (same row heads, same shortcodes).
- Text Editor (`b2-section`, Muted, max 720px), helps search engines and AI tools:
  `B2 Visuals is a video production company in Johannesburg. Every video here was filmed by Ben Badenhorst and the B2 Visuals crew, for artists, managers, labels and businesses across South Africa. Want one like these? <a href="/contact/">Get a quote</a>.`
- Shortcode `Block – Quote CTA`.

### D8. About (`/about/`)
- **Slug:** `about` · **Focus keyword:** `video production team Johannesburg`
- **Hero** (`b2-hero b2-section`, min height 60vh, background: a behind-the-scenes still of **the crew** at work, no visible gear brands):
  - `b2-badge`: `About us`
  - H1: `<span class="b2-kicker">About B2 Visuals</span>The team behind <em>your video.</em>`
  - Synopsis: `B2 Visuals is a video production company in Johannesburg. We produce video, advise on strategy and build studios and training platforms for businesses and artists across South Africa.`
- **Our story** — Grid 2 columns (team photo left, text right; stacked on mobile):
  - Image: a team photo on set. Alt: `The B2 Visuals team on a shoot in Johannesburg`
  - H2: `Our story`
  - Text: `B2 Visuals was founded by director Ben Badenhorst. [CONFIRM: 2–3 sentences: when the company started, what it set out to do, how it has grown.]`
  - Text: `Today we put together the right team for each job: directors, camera crew, sound, editors, producers and, for training platforms, the people who build them. Our work ranges from CEO messages and corporate functions to podcasts, training platforms and music videos, including Van West's Vuur En Vlam, which passed 370,000 views on YouTube.`
- **How we work** — H2 + 4 Icon Boxes (`b2-panel`, title H3):
  1. fas fa-users · `The right team for every job` — `We scale the crew to your project, from a small interview set-up to a multi-camera event.`
  2. fas fa-lightbulb · `Advice first` — `We help you work out what to make and how to use it before anything is filmed.`
  3. fas fa-receipt · `Quotes built around your job` — `Every job is different, so every quote is put together for your project.`
  4. fas fa-smile · `Calm, organised shoots` — `We aim to keep shoot days relaxed, so your people can be themselves on camera.`
- **Leadership** — small section: Image (Ben, 300×300, radius 50%) + H3 `Ben Badenhorst` + Text (Muted) `Founder and director` + Text: `[CONFIRM: 2 sentences about Ben's background.]` Add other key people the same way if you want to.
- **Where we work** — `b2-section`:
  - H2: `Video production in Johannesburg, Gauteng and across South Africa`
  - Text: `We're based in Johannesburg and work across Gauteng, including Roodepoort, Krugersdorp, Randburg, Sandton, Midrand and Pretoria. We also travel anywhere in South Africa, on location or in a studio in the city that suits you.`
  - Icon List, Inline, map-marker icons (Primary): `Johannesburg` · `Roodepoort` · `Krugersdorp` · `Randburg` · `Sandton` · `Midrand` · `Pretoria` · `Anywhere in South Africa`
- Text Editor, class `b2-photo-link`: `<a href="[PHOTOGRAPHY SITE URL]" target="_blank" rel="noopener">Need photos too? →</a>`
- Shortcode `Block – Quote CTA`.

### D9. Contact (`/contact/`)
- **Slug:** `contact` · **Focus keyword:** `video production quote`

**Build the form first: Fluent Forms → New Form → Blank Form**. Name it `Quote request`. Add fields in this order:

| # | Field type (Fluent Forms) | Label | Settings |
|---|---|---|---|
| 1 | Name Fields | `Your name` | Show **First Name** only, label "Your name", required |
| 2 | Simple Text | `Company or artist name` | optional |
| 3 | Email | `Email` | required |
| 4 | Phone/Mobile (or Simple Text if Phone isn't available) | `WhatsApp number` | placeholder `+27`, optional |
| 5 | Dropdown | `What do you need?` | required. Options: `Corporate & teleprompter video` · `Podcast or interview` · `Event or corporate function` · `Training videos or LMS` · `Testimonial video` · `Social media content` · `Strategy, campaign or studio build` · `Music video` · `Other` |
| 6 | Simple Text | `City or location` | placeholder `e.g. Pretoria, or a farm near Parys` |
| 7 | Radio | `Do you need a studio?` | `Yes` · `No` · `Not sure` (default Not sure), layout inline |
| 8 | Date / Time | `Preferred date (if you have one)` | date only, format d/m/Y |
| 9 | Dropdown | `Budget range` | `Not sure yet` · `Under R10 000` · `R10 000 – R25 000` · `R25 000 – R50 000` · `R50 000 – R100 000` · `R100 000+` (adjust the bands to suit you) |
| 10 | Simple Text | `Links or references` | placeholder `Your song, a video you love, your website` |
| 11 | Text Area | `Anything else?` | placeholder `What it's for, who it's for, any deadlines`, 3 rows |
| 12 | GDPR Agreement (or Checkbox) | | `I agree that B2 Visuals may contact me about this request.` required (POPIA consent) |
| 13 | Submit button | `Send my request` | |

Form Settings:
- **Confirmation:** Same page, message: `Thanks! We'll be in touch about your project. Want to chat now? WhatsApp us on [PHONE].`
- **Email Notifications → Admin notification:** To `[EMAIL]`. Subject: `New quote request: {inputs.dropdown} from {inputs.names.first_name}` (use the smartcode picker to insert your actual field names). Body: All Data. Reply-to: the visitor's email field.
- Copy the shortcode, e.g. `[fluentform id="1"]`.

Page build:
- **Hero** (no video; `b2-section b2-no-hero`, padding-bottom 32px):
  - `b2-badge`: `Get a quote`
  - H1: `<span class="b2-kicker">Get a video quote</span>Tell us what you <em>need.</em>`
  - Text: `Every job is different. Tell us about yours and we'll ask a few questions, suggest an approach and put together a quote.`
- **Form + details** — Grid 2 columns (form 1.6fr, details 1fr; stacked on mobile):
  - Left: container `b2-panel`, padding 32px: **Shortcode** `[fluentform id="1"]` (or the Fluent Forms widget), class `b2-form`.
  - Right: container `b2-panel`, padding 28px:
    - H2 (22px): `Prefer to chat?`
    - Button: `WhatsApp us` → wa.me link (new tab)
    - Text Editor (NAP, word for word):
      ```html
      <p><strong>B2 Visuals</strong><br>Video production company<br>Johannesburg, Gauteng, South Africa<br>Filming anywhere in South Africa<br><a href="tel:[PHONE]">[PHONE]</a><br><a href="mailto:[EMAIL]">[EMAIL]</a></p>
      ```
    - Text: `Follow the latest work on <a href="https://www.instagram.com/b.2.visuals/" target="_blank" rel="noopener">Instagram @b.2.visuals</a>.`
- **FAQ** — H2 `Questions before you book` + Accordion `b2-faq` (H3 titles, FAQ Schema switch OFF):

**Q: How do I get a quote?**  
A: Email us at info@b2visuals.co.za with what you need, where, and when. Every job is different, so we'll ask a few questions and then send a quote for your project.

**Q: How much does a video cost?**  
A: Every project is quoted on its own, because every job is different. Location, studio, crew size, travel and editing all shape the price.

**Q: Do you only make videos?**  
A: No. Besides video production, we offer photography and design, advise on video strategy and marketing campaigns, help businesses build in-house studios, and build training platforms (LMS) with the videos to go in them.

**Q: Do you travel outside Johannesburg?**  
A: Yes. B2 Visuals is based in Johannesburg and works anywhere in South Africa, including Pretoria, Midrand, Sandton, Randburg, Roodepoort and Krugersdorp.

**Q: Can you book a studio for us?**  
A: Yes. We can arrange a studio in the city that suits you. If you're not sure whether you need one, we'll advise you.

**Q: Do we need to supply anything?**  
A: Usually not. We bring what the shoot needs. We'll tell you what to prepare for your project, such as your key messages, outfits or, for music videos, the final mix of your song.


- HTML widget: paste `build/schema/03-contact-faq.html`.

### D10. SEO settings for every page (Rank Math)
Set these in the Rank Math panel (Elementor: top bar Rank Math icon; or in WordPress: Pages → Edit → Rank Math box → **Edit Snippet**). Fill **Title**, **Permalink** (slug) and **Description**, then the **Focus Keyword**.

| Page | Slug / URL | SEO title (chars) | Meta description (chars) | Focus keyword |
|---|---|---|---|---|
| Home | `/` | Video, Photo & Design Company Johannesburg | B2 Visuals (55) | Video production, photography and design in Johannesburg: corporate video, podcasts, events, training platforms, social content and brand design. (145) | video production company Johannesburg |
| Corporate & Teleprompter | `/corporate-teleprompter-videos/` | Corporate & Teleprompter Videos Johannesburg | B2 Visuals (57) | Corporate video production in Johannesburg: CEO messages, training and explainer videos, filmed with a teleprompter so your people can speak naturally. (151) | corporate video production Johannesburg |
| Podcasts & Interviews | `/podcasts-interviews/` | Podcast & Interview Production Johannesburg | B2 Visuals (56) | Video podcast and interview production in Johannesburg. We help plan, film and edit your show, with short clips for social media. (129) | podcast production Johannesburg |
| Events & Corporate Functions | `/events-corporate-functions/` | Corporate Event Videography Johannesburg | B2 Visuals (53) | Corporate functions, conferences, launches and award evenings filmed by our team: highlights videos, full recordings, interviews and social clips. (146) | corporate event videography Johannesburg |
| Training Videos & LMS | `/training-videos-lms/` | Training Videos & LMS Development | B2 Visuals (46) | Training and e-learning videos, plus a complete learning management system (LMS) for your staff or customers. Planned, produced and built by B2 Visuals. (152) | training video production and LMS |
| Testimonial Videos | `/testimonial-videos/` | Testimonial Video Production Johannesburg | B2 Visuals (54) | Client testimonial videos for your website, ads and social media. Real customers telling their story, filmed in Johannesburg and across South Africa. (149) | testimonial video production |
| Social Media Content | `/social-media-content/` | Social Media Content Creation Johannesburg | B2 Visuals (55) | Short videos for Instagram, TikTok, LinkedIn and Shorts, planned, filmed and edited by our team. Social media content creation in Johannesburg. (143) | social media content creation Johannesburg |
| Strategy & Studio Builds | `/strategy-studio-builds/` | Video Strategy & Studio Builds | B2 Visuals (43) | Advice on video strategy and marketing campaigns, and help to plan, design and set up your own in-house studio. B2 Visuals, Johannesburg. (137) | video marketing strategy and studio build |
| Photography & Design | `/photography-design/` | Photography & Design Johannesburg | B2 Visuals (46) | Corporate headshots, event and product photography, plus logos, brand identities, social graphics and presentations. B2 Visuals, Johannesburg. (142) | corporate photography and design Johannesburg |
| Music Videos | `/music-videos/` | Music Video Production South Africa | B2 Visuals (48) | Music videos for South African artists, made for YouTube, Instagram and TikTok. Afrikaans and English, filmed anywhere in SA by our team. (137) | music video production South Africa |
| About | `/about/` | About B2 Visuals | Video Production Team Johannesburg (53) | Meet the B2 Visuals team: a Johannesburg video production company founded by director Ben Badenhorst, working with businesses and artists across SA. (148) | video production team Johannesburg |
| Contact | `/contact/` | Get a Video Quote | B2 Visuals Johannesburg (43) | Request a quote for corporate video, podcasts, events, training platforms, studio builds, social content or music videos. Johannesburg, working across SA. (154) | video production quote |

For every page also check, in the Rank Math panel:
- **Advanced → Robots:** Index ✔, Follow ✔ (default).
- **Schema tab:** no schema (or "None"). The JSON-LD in your HTML widget does the job.
- **Social tab:** set a Facebook image (1200×630) for the home page and each project.
- Aim for the Rank Math score in the green, but don't stuff keywords. Each focus keyword appears in the H1 kicker, the SEO title, the description and once or twice in the body, and that's enough.

**Internal links already in the copy:** the home page links to every service, every service page links to related services and to the quote page, and About links to the services. When you add portfolio pages later, link each one from its service page.

---

## E. Schema, robots.txt and llms.txt

### E1. Schema: what goes where
Every file in `build/schema/` is ready to paste into an **HTML** widget at the bottom of that page. Replace `YOURDOMAIN.co.za` and every `[BRACKET]` first.

| File | Page | Types |
|---|---|---|
| `01-home-localbusiness.html` | Home | LocalBusiness + ProfessionalService (Johannesburg, serves all of SA, founder, sameAs) |
| `02-service-music-videos.html` | /music-videos/ | Service + FAQPage |
| `02-service-corporate-teleprompter-videos.html` | /corporate-teleprompter-videos/ | Service + FAQPage |
| `02-service-testimonial-videos.html` | /testimonial-videos/ | Service + FAQPage |
| `02-service-social-media-content.html` | /social-media-content/ | Service + FAQPage |
| `03-contact-faq.html` | /contact/ | FAQPage |
| `04-video-*.html` | Music Videos page now (one per embedded video); each project page later | VideoObject |
| *(automatic)* | every page | BreadcrumbList and Organization from Rank Math |

Notes:
- All the schema points to one business ID (`https://YOURDOMAIN.co.za/#organization`), the same ID Rank Math uses, so Google reads it as one business.
- **VideoObject `uploadDate`**: open each video on YouTube, look under the title for the date, and enter it as `YYYY-MM-DD`.
- **No review or star-rating schema** for your own testimonials (Google's rules don't allow it for reviews you publish about yourself).
- FAQ answers in the schema are **word for word** the same as on the page. If you change a FAQ on the page, change the schema too.
- Google now shows FAQ rich results mainly for government and health sites, but FAQPage markup still helps Google and AI assistants understand and quote your answers.
- **Test:** paste each page URL into Google's **Rich Results Test** and **validator.schema.org**. Fix anything red; yellow "optional" warnings are fine.

### E2. XML sitemap
Rank Math creates it at `https://YOURDOMAIN.co.za/sitemap_index.xml`. Submit it in **Google Search Console → Sitemaps**, and in **Bing Webmaster Tools** (sign in, "Import from Google Search Console": one click, and Bing feeds ChatGPT search and Copilot).

### E3. robots.txt
Rank Math → General Settings → **Edit robots.txt** → paste the contents of `build/robots.txt` → Save. (If Rank Math says the field is locked, a physical `robots.txt` exists in your site root: delete it with FileZilla first.)
It lets Google, Bing and the AI crawlers in (GPTBot, OAI-SearchBot, ChatGPT-User, ClaudeBot, Claude-SearchBot, Claude-User, PerplexityBot, Perplexity-User, Google-Extended, Applebot) and keeps everyone out of `/wp-admin/`.
Check it at `https://YOURDOMAIN.co.za/robots.txt`.

### E4. llms.txt
**Option A: Rank Math (if your version has the "LLMS Txt" module)**
1. Rank Math → Dashboard → Modules → turn on **LLMS Txt**.
2. Rank Math → General Settings → **LLMS Txt**: Post Types: **Pages** only. Exclude: Privacy Policy. In **Additional Content**, paste everything from `build/llms.txt` from "Key facts:" down to the end.
3. Save, then open `https://YOURDOMAIN.co.za/llms.txt`. It updates itself when you add pages.

**Option B: upload the file (works on any setup)**
1. Turn the Rank Math LLMS Txt module **off** (otherwise it can serve its own version).
2. Edit `build/llms.txt`: replace `YOURDOMAIN.co.za`, `[PHONE]`, `[EMAIL]`, `[PHOTOGRAPHY SITE URL]`.
3. FileZilla → connect with your Xneelo/Afrihost FTP details → upload `llms.txt` into `public_html` (the folder with `wp-config.php`).
4. Open `https://YOURDOMAIN.co.za/llms.txt` to check.
5. Re-upload it when you add a project.

### E5. Launch checklist
- [ ] Every `[PLACEHOLDER]` replaced; search each page for `[`.
- [ ] Every [CONFIRM] line checked or rewritten.
- [ ] No camera, lens, lighting or gear names anywhere: page text, image file names, alt text, video titles.
- [ ] One H1 per page (Rank Math's analysis flags extras).
- [ ] NAP identical on footer, contact page, Rank Math Local SEO, schema, Google Business Profile, Instagram bio.
- [ ] Test the quote form: you receive the email, the visitor sees the thank-you message.
- [ ] Test the WhatsApp button on your phone.
- [ ] Test every ▶ Play button (lightbox opens, video plays).
- [ ] Swipe every row on a phone; the next card should peek in.
- [ ] Turn on "Reduce motion" on your phone: the hero should show the still, cards shouldn't zoom.
- [ ] **PageSpeed Insights** (pagespeed.web.dev), mobile: aim 90+. If lower: check the hero MP4 is under 4 MB, images are WebP under the weights above, and WP Fastest Cache is on.
- [ ] Rich Results Test on Home, one service page, one project page.
- [ ] Search Console: submit sitemap, request indexing for Home and the four service pages.
- [ ] Google Business Profile: category **Video production service**, service area Gauteng + South Africa, website link, same phone, add your videos and photos.
- [ ] Delete the `b2-placeholder` class (or the CSS line) once all placeholders are gone.
