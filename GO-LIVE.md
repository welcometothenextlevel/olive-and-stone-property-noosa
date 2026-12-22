# Go-live checklist

The site is published first as a preview. Do these five things, in this order, when it moves to the real domain.

## 1. Remove `noindex`

Every page carries this line in its `<head>`, marked with a `PREVIEW` comment:

```html
<meta name="robots" content="noindex">
```

Delete it from all 22 HTML files (the 404 page can keep it). That includes the new guides hub (`guides.html`) and the four articles in `guides/`. Fastest way: open `_build/common.py`, set `PREVIEW = False`, and run `python3 _build/build.py`. Or search and delete the line by hand in each file.

## 2. Set the Formspree form ID

The three enquiry forms (`contact.html`, `sell.html`, `properties/9-kestrel-crescent-peregian-beach.html`) post to:

```html
action="https://formspree.io/f/FORM_ID"
```

1. Create a form at https://formspree.io with **mandy@oliveandstoneproperty.com.au** as the recipient.
2. Replace `FORM_ID` with the ID Formspree gives you (for example `xdkoqwzy`) in those three files, or once in `_build/common.py` (`FORMSPREE_ID`) and rebuild.
3. Send one test enquiry from each form and confirm it arrives.

Until the ID is set, the forms do not send anything: they show a message offering email or phone instead.

## 3. Add the `CNAME` file

Create a file named `CNAME` (no extension) in the root of the repository containing one line:

```
www.oliveandstonepropertynoosa.com.au
```

Then, at the domain registrar, point `www` to GitHub Pages with a CNAME record to `<github-username>.github.io`, and add the four GitHub Pages A records for the bare domain. In the repository settings under Pages, tick **Enforce HTTPS** once the certificate is issued.

The canonical tags, Open Graph URLs, sitemap and structured data already point to `https://www.oliveandstonepropertynoosa.com.au/`, so nothing else needs editing.

## 4. Submit the sitemap in Google Search Console

1. Add `https://www.oliveandstonepropertynoosa.com.au/` as a property in Search Console and verify it.
2. Under Sitemaps, submit `https://www.oliveandstonepropertynoosa.com.au/sitemap.xml`.
3. Use URL Inspection on the home page, `guides.html` and each article in `guides/`, and request indexing.

## 5. Add the site link to the Google Business Profile

In the Google Business Profile for Olive & Stone Property Noosa, set the Website field to `https://www.oliveandstonepropertynoosa.com.au/` and the appointment link to `https://www.oliveandstonepropertynoosa.com.au/contact.html`.

## Worth checking at the same time

- The old Wix URLs `/blank-1` (AML/CTF) and `/blank-2` (Privacy) will stop working. The new pages are `aml-ctf.html` and `privacy.html`.
- The buyer brief on `buy.html` shows “Date added: December 2026”. Update or remove it when the brief changes.
- When 9 Kestrel Crescent sells, move it from “Currently available” to the results list on `properties.html` and remove it from the home page and the Peregian Beach page.
- Open the share preview (paste the home URL into a Facebook or WhatsApp message) to confirm `assets/img/og-image.jpg` appears.
