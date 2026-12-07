# Put the B2 Visuals website live (no building needed)

The finished website is in **`website.zip`** (and unzipped in the `website/` folder).
It's plain HTML, so it doesn't need WordPress, plugins or a database.

## Upload it in cPanel (about 5 minutes)

1. Download **`website.zip`** from this repository.
2. Log in to cPanel (on Xneelo: konsoleH or cPanel) and open **File Manager**.
3. Open the **`public_html`** folder. If a WordPress site or a default `index.html` is there, move it into a backup folder first.
4. Click **Upload** and choose `website.zip`.
5. Back in `public_html`, right-click `website.zip` and choose **Extract**. Extract it into `public_html` itself.
6. Delete `website.zip` from the server.
7. In File Manager, open **Settings** and tick **Show Hidden Files**. Check that `.htaccess` is in `public_html`.
8. Turn on the free SSL certificate (Let's Encrypt / AutoSSL) for b2visuals.co.za in your hosting panel. `.htaccess` sends every visitor to `https://b2visuals.co.za`.

Then visit https://b2visuals.co.za.

> If the site shows a "too many redirects" error, your host handles https in a different way. Open `.htaccess` and put a `#` in front of the three lines under "Always use https://".

## After it's live

- **Google Search Console:** add b2visuals.co.za and submit `https://b2visuals.co.za/sitemap.xml`.
- **Google Business Profile:** use exactly "B2 Visuals", "Johannesburg, Gauteng" and info@b2visuals.co.za, the same as the website.
- **Bing Webmaster Tools:** import from Search Console.
- **Email:** make sure the info@b2visuals.co.za mailbox exists. Every button on the site emails it.

## What's on the site

| Page | Address |
|---|---|
| Home | / |
| 8 service pages | /corporate-teleprompter-videos/, /podcasts-interviews/, /events-corporate-functions/, /training-videos-lms/, /testimonial-videos/, /social-media-content/, /strategy-studio-builds/, /music-videos/ |
| About | /about/ |
| Contact | /contact/ |
| Privacy policy (POPIA) | /privacy-policy/ |
| 404 page, robots.txt (AI crawlers allowed), llms.txt, sitemap.xml | root |

- **No prices anywhere.** Every call to action is "Email us" and goes to info@b2visuals.co.za.
- **The contact form** opens a ready-made email in the visitor's own email app. Nothing is stored on the server, so there's nothing to set up and no spam database.
- **Schema** (LocalBusiness, Service, FAQPage, breadcrumbs) is already in every page.
- **Images** are AI-generated placeholders, so don't present them as past work. To swap one, upload a 1280×720 `.webp` with the same file name into `public_html/images/` (also replace the `-640` version, at 640×360).

## Changing text later

Edit the copy in `build/tools/build_site.py` (page text) or `build/tools/content.py` (FAQs, SEO titles).
Then run `python3 build/tools/build_site.py` and upload the new `website.zip`.
You can also edit any `index.html` straight in cPanel's File Manager (right-click, **Edit**).
