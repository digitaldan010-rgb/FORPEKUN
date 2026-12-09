/**
 * Rank Secret Santa → Google Sheet copy.
 * Paste into Extensions → Apps Script in your sheet, then Deploy → Web app
 * (Execute as: Me, Who has access: Anyone). Put the /exec URL in Netlify as
 * SHEET_WEBHOOK_URL and the secret below as SHEET_SECRET.
 * Matches are never sent here, so the draw stays secret.
 */

const SPREADSHEET_ID = '1b3FGqu0CiLg0es2euKg4UODYVWiAim2X8nvA5z2K8Y0'; // Decembizzy
const TAB = 'Secret Santa';
const SECRET = 'PASTE_YOUR_SECRET_HERE'; // must match SHEET_SECRET in Netlify
const HEADERS = ['Joined', 'Name', 'Email', 'Team', 'Wishlist added?', 'Idea 1', 'Idea 2', 'Idea 3', 'Likes', 'Avoid', 'Hints', 'Last updated'];

function doPost(e) {
  let p = {};
  try { p = JSON.parse(e.postData.contents); } catch (err) { return out({ ok: false }); }
  if (p.secret !== SECRET || !p.email) return out({ ok: false });

  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    const sheet = getSheet();
    const emails = sheet.getRange(1, 3, Math.max(sheet.getLastRow(), 1), 1).getValues().map(r => String(r[0]).toLowerCase());
    const rowIndex = emails.indexOf(String(p.email).toLowerCase()) + 1; // 0 = not found

    if (p.action === 'remove') {
      if (rowIndex > 1) sheet.deleteRow(rowIndex);
      return out({ ok: true });
    }

    const ideas = p.ideas || [];
    const row = [
      new Date(p.joined), clean(p.name), clean(p.email), clean(p.team),
      ideas.filter(String).length ? 'Yes' : 'No',
      clean(ideas[0]), clean(ideas[1]), clean(ideas[2]),
      clean(p.likes), clean(p.avoid), clean(p.hints), new Date(),
    ];
    if (rowIndex > 1) sheet.getRange(rowIndex, 1, 1, row.length).setValues([row]);
    else sheet.appendRow(row);
    return out({ ok: true });
  } finally {
    lock.releaseLock();
  }
}

function getSheet() {
  const ss = SpreadsheetApp.openById(SPREADSHEET_ID);
  let sheet = ss.getSheetByName(TAB);
  if (!sheet) sheet = ss.insertSheet(TAB);
  if (sheet.getLastRow() === 0) {
    sheet.appendRow(HEADERS);
    sheet.getRange(1, 1, 1, HEADERS.length).setFontWeight('bold');
    sheet.setFrozenRows(1);
  }
  return sheet;
}

function doGet() {
  return out({ ok: true, tab: getSheet().getName() });
}

// Run once from the editor to approve access and create the tab.
function testSetup() {
  getSheet();
}

function clean(v) {
  const s = String(v || '').trim().slice(0, 400);
  return /^[=+\-@]/.test(s) ? "'" + s : s;
}

function out(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
}
