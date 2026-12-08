# Merry Rankmas RSVP

## 1. Connect your Google Sheet (5 mins)
1. Open your RSVP Google Sheet → **Extensions → Apps Script**.
2. Delete what's there, paste everything from `apps-script.gs`, then save.
3. **Deploy → New deployment → Web app**
   - Execute as: **Me**
   - Who has access: **Anyone**
4. Authorise it, then copy the **Web app URL** (ends in `/exec`).
5. In `index.html`, paste it into `const SCRIPT_URL = '';`

Responses land in a **Responses** tab (Timestamp, Name, Phone, Attending).
A **Summary** tab shows the Yes / No / Total counts.

## 2. Get the shareable link
Go to app.netlify.com/drop → drag this folder in → share the link on WhatsApp/SMS.
