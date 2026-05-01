# Fix: "Get in Touch" Button & Email Link Not Working (Desktop/Laptop)

## Root Cause Analysis

Two independent but related issues affect desktop/laptop users:

### Issue 1 — "Get in Touch" Button Unresponsive

Common causes (in order of likelihood):

| Cause | Symptom |
|---|---|
| Missing or empty `href` on `<a>` tag | Click does nothing, no cursor change |
| `pointer-events: none` CSS on button or overlay | Cursor changes but click never fires |
| Overlapping invisible element blocking clicks | Click lands on wrong element |
| `e.preventDefault()` without follow-up action | Handler fires but nothing happens |
| JS scroll-to-section but section has wrong `id` | Page jumps to top or does nothing |
| Modal not initialized (missing JS import) | Click fires but modal never opens |

### Issue 2 — Email Link Not Opening

Common causes:

| Cause | Symptom |
|---|---|
| Missing `mailto:` prefix | Browser tries to navigate to `email@domain.com` as URL |
| `href=""` or `href="#"` | No email client opens |
| `e.preventDefault()` blocking it | Nothing happens |
| `target="_blank"` + popup blocker | Blocked silently on desktop |

---

## Code Fixes

### Fix A — Anchor-based "Get in Touch" button (scrolls to contact section)

**Broken:**
```html
<a href="" class="btn-contact">Get in Touch</a>
<!-- or -->
<a href="#" class="btn-contact">Get in Touch</a>
<!-- or -->
<button class="btn-contact">Get in Touch</button>
```

**Fixed:**
```html
<a href="#contact" class="btn-contact">Get in Touch</a>
```

Make sure the contact section has the matching `id`:
```html
<section id="contact">
  <!-- contact form or details here -->
</section>
```

---

### Fix B — "Get in Touch" button that opens a mailto link directly

```html
<a href="mailto:hello@iq-hub.com" class="btn-contact">Get in Touch</a>
```

---

### Fix C — "Get in Touch" button that opens a contact form/modal (JavaScript)

**Broken pattern:**
```js
document.querySelector('.btn-contact').addEventListener('click', function(e) {
  e.preventDefault();
  // missing: openModal() call or similar
});
```

**Fixed:**
```js
document.querySelector('.btn-contact').addEventListener('click', function(e) {
  e.preventDefault();
  document.getElementById('contact-modal').style.display = 'flex'; // or use your modal API
});
```

---

### Fix D — Email link broken (missing mailto:)

**Broken:**
```html
<a href="hello@iq-hub.com">hello@iq-hub.com</a>
```

**Fixed:**
```html
<a href="mailto:hello@iq-hub.com">hello@iq-hub.com</a>
```

---

### Fix E — CSS blocking clicks (pointer-events or z-index)

If neither the href nor JS is the problem, inspect in browser DevTools:

```css
/* Check for this on the button or any parent element: */
pointer-events: none;   /* ← removes all click ability */
z-index: -1;            /* ← element rendered behind others */
visibility: hidden;     /* ← invisible and unclickable */
opacity: 0;             /* ← invisible but still blocks if z-index is high */
```

**Fix — ensure the button is fully interactive:**
```css
.btn-contact {
  pointer-events: auto;
  position: relative;
  z-index: 10;
  cursor: pointer;
}
```

---

### Fix F — React / Next.js / Vue component (if using a framework)

**Broken (Next.js Link used incorrectly):**
```jsx
<Link href="">
  <button>Get in Touch</button>
</Link>
```

**Fixed:**
```jsx
<a href="mailto:hello@iq-hub.com" className="btn-contact">
  Get in Touch
</a>

{/* OR — scroll to section */}
<a href="#contact" className="btn-contact">
  Get in Touch
</a>
```

---

## How to Diagnose in 60 Seconds (DevTools)

1. Open Chrome / Firefox on desktop.
2. Right-click the broken button → **Inspect**.
3. Check the `href` attribute in the HTML panel.
4. In the **Styles** panel, search for `pointer-events` on the element and its parents.
5. In the **Console** tab, click the button and look for JS errors (red lines).
6. In the **Network** tab, watch for any failed requests when clicking.

---

## Emergency Patch (drop-in JavaScript)

If you need an immediate fix without touching the original HTML/CSS, paste this
`<script>` just before `</body>`:

```html
<script>
// Emergency patch — fixes unresponsive "Get in Touch" button and email links.
(function () {
  // Fix 1: "Get in Touch" button — scroll to #contact or open mailto
  var contactBtns = document.querySelectorAll(
    'a[href=""], a[href="#"], button.btn-contact, a.btn-contact, [data-action="contact"]'
  );
  contactBtns.forEach(function (el) {
    el.style.pointerEvents = 'auto';
    el.style.cursor = 'pointer';
    el.addEventListener('click', function (e) {
      e.preventDefault();
      var target = document.getElementById('contact');
      if (target) {
        target.scrollIntoView({ behavior: 'smooth' });
      } else {
        window.location.href = 'mailto:hello@iq-hub.com'; // replace with real address
      }
    });
  });

  // Fix 2: Email links missing mailto: prefix
  var allLinks = document.querySelectorAll('a');
  allLinks.forEach(function (link) {
    var href = link.getAttribute('href') || '';
    // Looks like an email but missing mailto:
    if (/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(href)) {
      link.setAttribute('href', 'mailto:' + href);
    }
  });
})();
</script>
```

> **Note:** Replace `hello@iq-hub.com` in the script with your actual contact email.
> This patch is safe to deploy immediately while a permanent fix is prepared.

---

## Permanent Fix Checklist

- [ ] Locate the "Get in Touch" button in your HTML/JSX/Vue template
- [ ] Set `href="#contact"` (scroll) or `href="mailto:your@email.com"` (direct)
- [ ] Verify the contact `<section id="contact">` exists if using scroll
- [ ] Check all `<a>` email links have `mailto:` prefix
- [ ] Remove any `pointer-events: none` from button or parent elements
- [ ] Test on Chrome, Firefox, Edge on desktop after the fix
