/**
 * Merry Rankmas RSVP: adds a row to this sheet for every YES / NO response.
 * Paste into Extensions → Apps Script inside the RSVP Google Sheet, then deploy
 * as a web app (see README.md). It writes to the Decembizzy sheet by ID.
 */

const SPREADSHEET_ID = '1b3FGqu0CiLg0es2euKg4UODYVWiAim2X8nvA5z2K8Y0'; // Decembizzy
const SHEET_NAME = 'Responses';   // tab for the guest list (created if missing)
const SUMMARY_NAME = 'Summary';   // tab with live counts (created if missing)
const HEADERS = ['Timestamp', 'Name', 'Phone', 'Attending?'];

function doPost(e) {
  const p = (e && e.parameter) || {};
  if (p.website) return json({ ok: true });                 // honeypot for bots
  const answer = p.attending === 'Yes' ? 'Yes' : p.attending === 'No' ? 'No' : '';
  if (!clean(p.name) || !answer) return json({ ok: false, error: 'missing' });

  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    const ss = SpreadsheetApp.openById(SPREADSHEET_ID);
    let sheet = ss.getSheetByName(SHEET_NAME);
    if (!sheet) sheet = ss.insertSheet(SHEET_NAME, 0);
    if (sheet.getLastRow() === 0) {
      sheet.appendRow(HEADERS);
      sheet.getRange(1, 1, 1, HEADERS.length).setFontWeight('bold');
      sheet.setFrozenRows(1);
    }
    sheet.appendRow([new Date(), clean(p.name), clean(p.phone), answer]);
    ensureSummary(ss);
    return json({ ok: true });
  } finally {
    lock.releaseLock();
  }
}

function ensureSummary(ss) {
  if (ss.getSheetByName(SUMMARY_NAME)) return;
  const s = ss.insertSheet(SUMMARY_NAME);
  const r = "'" + SHEET_NAME + "'!D:D";
  s.getRange('A1:B4').setValues([
    ['Merry Rankmas RSVP', ''],
    ['Attending (Yes)', '=COUNTIF(' + r + ',"Yes")'],
    ["Can't make it (No)", '=COUNTIF(' + r + ',"No")'],
    ['Total responses', '=B2+B3'],
  ]);
  s.getRange('A1').setFontWeight('bold').setFontSize(14);
  s.setColumnWidth(1, 200);
}

function doGet() {
  return json({ ok: true, form: 'Merry Rankmas RSVP', sheet: SpreadsheetApp.openById(SPREADSHEET_ID).getName() });
}

// Run this once from the editor (select testSetup → Run) to approve access and add a test row.
function testSetup() {
  doPost({ parameter: { name: 'TEST - delete me', phone: '', attending: 'Yes' } });
}

// Trim, cap length, and stop text like "=SUM(...)" running as a formula.
function clean(value) {
  const s = String(value || '').trim().slice(0, 120);
  return /^[=+\-@]/.test(s) ? "'" + s : s;
}

function json(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
}
