/* Куратордың Google кестесіне қойылатын Apps Script мәтіні (results.html көшіртеді; %KEY% — осы куратордың оқу кілті) */
window.GAS = `/* JUZ40 · Сұрақ конструкторы → нәтижелер кестесі */
var KEY = '%KEY%';   // нәтижелерді оқу кілті: ешкімге берме
var HEAD = ['Тапсырды', 'Тест', 'Оқушы', 'Балл', 'Барлығы', '%', 'Минут', 'Талпыныс', 'Қайталау керек', 'Код'];

function sheet_(name, head) {
  var ss = SpreadsheetApp.getActiveSpreadsheet(), sh = ss.getSheetByName(name);
  if (!sh) { sh = ss.insertSheet(name, 0); if (head) { sh.appendRow(head); sh.setFrozenRows(1); sh.getRange(1, 1, 1, head.length).setFontWeight('bold'); } }
  return sh;
}
function json_(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
function txt_(v, n) { v = String(v == null ? '' : v).replace(/[\\u0000-\\u001f]+/g, ' ').slice(0, n).trim(); return /^[=+\\-@]/.test(v) ? "'" + v : v; }
function num_(v, max) { v = Math.floor(Number(v)); return isFinite(v) ? Math.max(0, Math.min(max, v)) : 0; }

function doGet() { return ContentService.createTextOutput('JUZ40: кесте жұмыс істеп тұр'); }

function doPost(e) {
  var lock = LockService.getScriptLock();
  try {
    var d = JSON.parse(e.postData.contents), sh, last;
    if (d.read !== undefined) {
      if (d.read !== KEY) return json_({ok: false, err: 'key'});
      sh = sheet_('Нәтижелер', HEAD); last = sh.getLastRow();
      var all = last > 1 ? sh.getRange(2, HEAD.length, last - 1, 1).getValues().map(function (r) { return String(r[0]); }).filter(String) : [];
      return json_({ok: true, url: SpreadsheetApp.getActiveSpreadsheet().getUrl(), codes: all});
    }
    var code = String(d.c || '');
    if (!/^JZ1\\.[\\w-]{20,200}$/.test(code)) return json_({ok: false, err: 'code'});
    var name = txt_(d.n, 60), test = txt_(d.t, 90), k = num_(d.k, 200), s = Math.min(k, num_(d.s, 200));
    if (!name || !k) return json_({ok: false, err: 'data'});
    lock.waitLock(25000);
    sh = sheet_('Нәтижелер', HEAD); last = sh.getLastRow();
    var tries = 1;
    if (last > 1) {
      var old = sh.getRange(2, 1, last - 1, HEAD.length).getValues(), i;
      for (i = 0; i < old.length; i++) {
        if (old[i][9] === code) return json_({ok: true, dup: true});
        if (String(old[i][2]) === name.replace(/^'/, '') && String(old[i][1]) === test.replace(/^'/, '')) tries++;
      }
    }
    var pc = Math.round(s / k * 100);
    sh.appendRow([new Date(num_(d.ts, 4294967295) * 1000), test, name, s, k, pc, Math.round(num_(d.sec, 65535) / 6) / 10, tries, txt_(d.w, 300), code]);
    journal_(test, name, pc);
    return json_({ok: true});
  } catch (err) { return json_({ok: false, err: String(err)}); }
  finally { try { lock.releaseLock(); } catch (x) {} }
}

/* «Журнал»: жолда — оқушы, бағанда — тест, ұяшықта — ең жоғары нәтиже, % */
function journal_(test, name, pc) {
  var j = sheet_('Журнал', ['Оқушы']), v = j.getDataRange().getValues(), T = test.replace(/^'/, ''), N = name.replace(/^'/, ''), r = -1, c = v[0].map(String).indexOf(T), i;
  for (i = 1; i < v.length; i++) if (String(v[i][0]) === N) { r = i; break; }
  if (c < 1) { c = v[0].length; j.getRange(1, c + 1).setValue(test).setFontWeight('bold').setWrap(true); }
  if (r < 0) { r = v.length; j.getRange(r + 1, 1).setValue(name); }
  var old = v[r] && v[r][c];
  if (old === undefined || old === '' || Number(old) < pc) j.getRange(r + 1, c + 1).setValue(pc);
}
`;
