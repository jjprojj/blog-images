/**
 * N잡계산소 인스타 캐러셀 + 스레드 자동 게시 (2026-12-09, 뤼에 코드에서 전환)
 * '게시' 탭에서 상태가 '승인'인 글을 예약시각(KST)에 인스타 캐러셀로 올리고, 이어서 스레드(앞 3장 + 글)에도 올립니다.
 * 게시 요일: 수·목·금·토 10:30 (예약시각이 비어 있으면 다음 빈 게시일 10:30을 자동으로 채움)
 * 이미지: GitHub Pages njob/번호/01~06.jpg
 * 토큰: 스크립트 속성 IG_TOKEN, THREADS_TOKEN (코드나 시트에 적지 않음)
 */

const IG_USER_ID = '17841443486687715';           // @smartmyjob (구 ruee_look, 계정 ID는 이름을 바꿔도 그대로)
const GRAPH = 'https://graph.instagram.com/v23.0';
const IMAGE_BASE = 'https://jjprojj.github.io/blog-images/njob/';
const POST_TAB = '게시';
const POST_HEAD = ['번호', '주제', '제목', '캡션', '해시태그', '상태', '예약시각', '인스타ID', '비고', '스레드글', '스레드ID', '스레드결과', '장수'];
const PCOL = { NO: 1, TOPIC: 2, TITLE: 3, CAPTION: 4, TAGS: 5, STATUS: 6, TIME: 7, POST_ID: 8, NOTE: 9, THREADS_TEXT: 10, THREADS_ID: 11, THREADS_RESULT: 12, SLIDES: 13 };
const SLIDES_DEFAULT = 6;
const POST_DAYS = [3, 4, 5, 6];                   // 0=일 … 3=수 4=목 5=금 6=토
const POST_HOUR = 10, POST_MIN = 30;

function postTab_() {
  return SpreadsheetApp.getActiveSpreadsheet().getSheetByName(POST_TAB);
}

function fmtTime_(d) {
  return Utilities.formatDate(d, 'Asia/Seoul', 'yyyy-MM-dd HH:mm');
}

function getIgToken_() {
  const t = PropertiesService.getScriptProperties().getProperty('IG_TOKEN');
  if (!t) throw new Error('스크립트 속성에 IG_TOKEN 이 없습니다.');
  return t.trim();
}

// 요청 한도(rate limit) 오류인지 판별
function isLimitError_(msg) {
  return /request limit|rate limit|too many|limit reached|\(#4\)|\(#17\)|\(#32\)|\(#613\)|"code"\s*:\s*(4|17|32|613)\b/i.test(String(msg));
}

function igPost_(path, params) {
  params.access_token = getIgToken_();
  const res = UrlFetchApp.fetch(GRAPH + path, { method: 'post', payload: params, muteHttpExceptions: true });
  const json = JSON.parse(res.getContentText() || '{}');
  if (res.getResponseCode() !== 200 || json.error) {
    throw new Error('인스타 오류 ' + res.getResponseCode() + ': ' + (json.error ? json.error.message : res.getContentText().slice(0, 200)));
  }
  return json;
}

function igGet_(path) {
  const sep = path.indexOf('?') >= 0 ? '&' : '?';
  const res = UrlFetchApp.fetch(GRAPH + path + sep + 'access_token=' + encodeURIComponent(getIgToken_()), { muteHttpExceptions: true });
  const json = JSON.parse(res.getContentText() || '{}');
  if (json.error) throw new Error('인스타 오류 ' + res.getResponseCode() + ': ' + json.error.message);
  return json;
}

function imageUrls_(no) {
  const urls = [];
  let n = SLIDES_DEFAULT;
  try {
    const rows = postTab_().getDataRange().getValues();
    for (let r = 1; r < rows.length; r++) {
      if (String(rows[r][PCOL.NO - 1]).trim() === String(no)) { const v = Number(rows[r][PCOL.SLIDES - 1]); if (v >= 2 && v <= 10) n = v; break; }
    }
  } catch (e) {}
  for (let i = 1; i <= n; i++) urls.push(IMAGE_BASE + no + '/' + ('0' + i).slice(-2) + '.jpg');
  return urls;
}

// 컨테이너 여러 개를 한꺼번에 확인: 처음 3초 기다린 뒤 5초 간격으로 최대 12번, 아직 안 끝난 것만 다시 묻는다
function waitAllReady_(ids) {
  Utilities.sleep(3000);
  let pending = ids.slice();
  for (let n = 0; n < 12 && pending.length; n++) {
    const next = [];
    pending.forEach(function (id) {
      const st = igGet_('/' + id + '?fields=status_code').status_code;
      if (st === 'FINISHED') return;
      if (st === 'ERROR' || st === 'EXPIRED') throw new Error('컨테이너 상태 ' + st);
      next.push(id);
    });
    pending = next;
    if (pending.length) Utilities.sleep(5000);
  }
  if (pending.length) throw new Error('컨테이너 준비 시간 초과');
}

// 캐러셀: 장별 컨테이너 → 상태 확인 → 묶음 컨테이너 → 확인 → 게시
function publishCarousel_(no, caption) {
  const children = imageUrls_(no).map(function (url) {
    return igPost_('/' + IG_USER_ID + '/media', { image_url: url, is_carousel_item: 'true' }).id;
  });
  waitAllReady_(children);
  const parent = igPost_('/' + IG_USER_ID + '/media', {
    media_type: 'CAROUSEL', children: children.join(','), caption: caption
  }).id;
  waitAllReady_([parent]);
  return igPost_('/' + IG_USER_ID + '/media_publish', { creation_id: parent }).id;
}

// 실패 처리: 최대 4번 재시도(한도 오류는 약 70분 뒤, 그 밖의 오류는 약 30분 뒤), 끝내 실패하면 메일 1통
const MAX_RETRY = 4, LIMIT_WAIT_MIN = 70, OTHER_WAIT_MIN = 30;
const ALERT_MAIL = 'jaeukstark@gmail.com';

function handlePublishFail_(sh, rowNo, no, e) {
  const msg = String((e && e.message) || e).slice(0, 200);
  const props = PropertiesService.getScriptProperties();
  const key = 'RETRY_' + no;
  const n = Number(props.getProperty(key) || 0) + 1;
  const limit = isLimitError_(msg);
  if (n <= MAX_RETRY) {
    props.setProperty(key, String(n));
    const when = new Date(Date.now() + (limit ? LIMIT_WAIT_MIN : OTHER_WAIT_MIN) * 60000);
    sh.getRange(rowNo, PCOL.STATUS).setValue('재시도대기');
    sh.getRange(rowNo, PCOL.TIME).setValue(fmtTime_(when));
    sh.getRange(rowNo, PCOL.NOTE).setValue((limit ? '요청 한도 초과' : '게시 오류') + ' · 재시도 ' + n + '/' + MAX_RETRY + ' (' + fmtTime_(when) + ') · ' + msg);
  } else {
    props.deleteProperty(key);
    sh.getRange(rowNo, PCOL.STATUS).setValue('게시실패');
    sh.getRange(rowNo, PCOL.NOTE).setValue('게시 실패(재시도 ' + MAX_RETRY + '번 모두 실패) · ' + msg);
    sendFailMail_(no, msg, rowNo);
  }
}

function sendFailMail_(no, msg, rowNo) {
  try {
    const ss = SpreadsheetApp.getActiveSpreadsheet();
    const link = ss.getUrl() + '#gid=' + postTab_().getSheetId();
    MailApp.sendEmail(ALERT_MAIL, '[N잡계산소] 인스타 게시 실패: ' + no + '번',
      'N잡계산소 ' + no + '번 글을 인스타에 올리지 못했어요. (재시도 ' + MAX_RETRY + '번 모두 실패)\n\n' +
      '오류: ' + msg + '\n\n시트 (게시 탭 ' + rowNo + '행):\n' + link + '\n\n' +
      '다시 올리려면 채팅에서 말씀해 주세요. 시트 상태가 "게시실패"로 남아 있고, 더 이상 자동 재시도하지 않아요.');
  } catch (err) {
    Logger.log('실패 메일 발송 오류: ' + err.message);
  }
}

// 트리거가 30분마다 실행: 예약시각이 지난 '승인'·'재시도대기' 글을 게시
function publishDue() {
  const lock = LockService.getScriptLock();
  if (!lock.tryLock(1000)) return;
  try {
    assignSchedule();
    const sh = postTab_();
    const last = sh.getLastRow();
    if (last < 2) return;
    const rows = sh.getRange(2, 1, last - 1, PCOL.SLIDES).getValues();
    const now = new Date();
    for (let i = 0; i < rows.length; i++) {
      const r = rows[i];
      const st = r[PCOL.STATUS - 1];
      const when = thrToDate_(r[PCOL.TIME - 1]);
      // 스레드 미연결로 남은 게시완료 행: 토큰이 생기면 게시 후 24시간 안에 한 번 더 시도
      if (st === '게시완료' && String(r[PCOL.THREADS_TEXT - 1]).trim() && !String(r[PCOL.THREADS_ID - 1]).trim() &&
          /미연결/.test(String(r[PCOL.THREADS_RESULT - 1])) && hasThreadsToken_() && when && now.getTime() - when.getTime() < 24 * 3600000) {
        threadsPost_(sh, i + 2, r, String(r[PCOL.NO - 1]).trim());
        break;
      }
      if ((st !== '승인' && st !== '재시도대기') || !when || when > now) continue;
      const rowNo = i + 2;
      const no = String(r[PCOL.NO - 1]).trim();
      const caption = String(r[PCOL.CAPTION - 1]).trim() + '\n\n' + String(r[PCOL.TAGS - 1]).trim();
      try {
        const postId = publishCarousel_(no, caption);
        PropertiesService.getScriptProperties().deleteProperty('RETRY_' + no);
        sh.getRange(rowNo, PCOL.STATUS).setValue('게시완료');
        sh.getRange(rowNo, PCOL.POST_ID).setValue(postId);
        sh.getRange(rowNo, PCOL.NOTE).setValue('게시 ' + Utilities.formatDate(new Date(), 'Asia/Seoul', 'MM/dd HH:mm'));
        threadsPost_(sh, rowNo, r, no); // 스레드 실패는 인스타 결과에 영향 없음
      } catch (e) {
        handlePublishFail_(sh, rowNo, no, e);
      }
      break; // 한 번에 1개만
    }
  } finally {
    lock.releaseLock();
  }
}

// 메일 권한 확인용 (보내지 않고 권한만 요청)
function authMail() {
  Logger.log('메일 일일 할당량 남음: ' + MailApp.getRemainingDailyQuota());
}

// '승인'인데 예약시각이 비어 있는 글에 다음 빈 게시일(수·목·금·토) 10:30을 채움
function assignSchedule() {
  const sh = postTab_();
  const last = sh.getLastRow();
  if (last < 2) return;
  const rows = sh.getRange(2, 1, last - 1, PCOL.NOTE).getValues();
  const taken = {};
  rows.forEach(function (r) {
    const t = thrToDate_(r[PCOL.TIME - 1]);
    if (t && (r[PCOL.STATUS - 1] === '승인' || r[PCOL.STATUS - 1] === '게시완료')) taken[Utilities.formatDate(t, 'Asia/Seoul', 'yyyy-MM-dd')] = true;
  });
  for (let i = 0; i < rows.length; i++) {
    if (rows[i][PCOL.STATUS - 1] !== '승인' || rows[i][PCOL.TIME - 1]) continue;
    const slot = nextSlot_(new Date(), taken, POST_DAYS);
    taken[Utilities.formatDate(slot, 'Asia/Seoul', 'yyyy-MM-dd')] = true;
    sh.getRange(i + 2, PCOL.TIME).setValue(fmtTime_(slot));
  }
}

function nextSlot_(from, taken, days) {
  const d = new Date(from.getTime());
  for (let k = 0; k < 60; k++) {
    const kst = Utilities.formatDate(d, 'Asia/Seoul', 'yyyy-MM-dd');
    const dow = Number(Utilities.formatDate(d, 'Asia/Seoul', 'u')) % 7; // 1=월 … 7=일 → 0=일
    const slot = new Date(kst + 'T' + ('0' + POST_HOUR).slice(-2) + ':' + ('0' + POST_MIN).slice(-2) + ':00+09:00');
    if (days.indexOf(dow) >= 0 && !taken[kst] && slot > from) return slot;
    d.setDate(d.getDate() + 1);
  }
  throw new Error('예약 가능한 날짜를 찾지 못했습니다.');
}

// 게시하지 않고 연결만 확인: 계정 이름 조회 + 표지 이미지로 임시 컨테이너 생성(게시 안 됨, 24시간 뒤 자동 소멸)
function testInstagram() {
  let msg;
  try {
    const me = igGet_('/me?fields=username');
    igPost_('/' + IG_USER_ID + '/media', { image_url: IMAGE_BASE + '1/01.jpg', is_carousel_item: 'true' });
    msg = '인스타 연결 성공: @' + me.username + ' / 이미지 불러오기 OK (게시는 하지 않았어요)';
  } catch (e) {
    msg = '인스타 연결 실패: ' + e.message;
  }
  diagWrite_('인스타 연결', msg);
  try { SpreadsheetApp.getUi().alert(msg); } catch (e) { Logger.log(msg); }
}

// 토큰 60일 만료 대비: 1주일마다 갱신
function refreshIgToken() {
  const res = UrlFetchApp.fetch('https://graph.instagram.com/refresh_access_token?grant_type=ig_refresh_token&access_token='
    + encodeURIComponent(getIgToken_()), { muteHttpExceptions: true });
  const json = JSON.parse(res.getContentText() || '{}');
  if (json.access_token) PropertiesService.getScriptProperties().setProperty('IG_TOKEN', json.access_token);
  else Logger.log('토큰 갱신 실패: ' + res.getContentText());
  refreshThreadsToken_();
}

function setupTriggers() {
  ScriptApp.getProjectTriggers().forEach(function (t) {
    if (['publishDue', 'refreshIgToken', 'generatePendingImages'].indexOf(t.getHandlerFunction()) >= 0) ScriptApp.deleteTrigger(t);
  });
  ScriptApp.newTrigger('publishDue').timeBased().everyMinutes(30).create();
  ScriptApp.newTrigger('refreshIgToken').timeBased().everyWeeks(1).onWeekDay(ScriptApp.WeekDay.SUNDAY).atHour(4).create();
  diagWrite_('트리거', 'publishDue 30분마다 + refreshIgToken 매주 일 04시 설정 ' + fmtTime_(new Date()));
}

// 한 번만 실행: '게시' 탭 만들기 + 뤼에 시절 탭은 이름 앞에 '보관_'를 붙여 보관
function setupNjob() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  ['시리즈', '슬라이드', '코디풀', '사용량', '설정'].forEach(function (n) {
    const s = ss.getSheetByName(n);
    if (s && !ss.getSheetByName('보관_' + n)) s.setName('보관_' + n);
  });
  let sh = ss.getSheetByName(POST_TAB);
  if (!sh) {
    sh = ss.insertSheet(POST_TAB, 0);
    sh.getRange(1, 1, 1, POST_HEAD.length).setValues([POST_HEAD]).setFontWeight('bold');
    sh.setFrozenRows(1);
    sh.getRange(2, PCOL.TIME, 998, 1).setNumberFormat('@'); // 예약시각은 글자로 둠(시간대 어긋남 방지)
    sh.getRange(2, PCOL.NO, 998, 1).setNumberFormat('@');
  }
  diagWrite_('시트 설정', '게시 탭 준비 완료 ' + fmtTime_(new Date()));
}

// 점검 결과를 '점검' 탭에 한 줄씩 남김 (채팅에서 시트로 확인)
function diagWrite_(name, msg) {
  try {
    const ss = SpreadsheetApp.getActiveSpreadsheet();
    let sh = ss.getSheetByName('점검');
    if (!sh) { sh = ss.insertSheet('점검'); sh.getRange(1, 1, 1, 3).setValues([['시각', '항목', '결과']]).setFontWeight('bold'); }
    sh.appendRow([fmtTime_(new Date()), name, msg]);
  } catch (e) { Logger.log('점검 기록 오류: ' + e.message); }
}

// 현재 설정된 트리거 목록을 '점검' 탭에 기록
function diagTriggers() {
  const list = ScriptApp.getProjectTriggers().map(function (t) { return t.getHandlerFunction() + '(' + t.getEventType() + ')'; });
  diagWrite_('트리거 목록', list.join(', ') || '없음');
}


// ===== 스레드(Threads) 동시 게시 =====
// 스크립트 속성: THREADS_TOKEN(사용자가 직접 저장), THREADS_USER_ID(checkThreads가 자동 저장)
const TAPI = 'https://graph.threads.net/v1.0';
const THREADS_IMAGES = 3;      // 인스타 앞 3장
const THREADS_MAX_CHARS = 500;

function hasThreadsToken_() {
  return !!PropertiesService.getScriptProperties().getProperty('THREADS_TOKEN');
}

function tcall_(method, path, params) {
  const token = (PropertiesService.getScriptProperties().getProperty('THREADS_TOKEN') || '').trim();
  if (!token) throw new Error('THREADS_TOKEN 없음');
  let res;
  if (method === 'get') {
    const q = Object.keys(params || {}).map(function (k) { return k + '=' + encodeURIComponent(params[k]); }).concat('access_token=' + encodeURIComponent(token)).join('&');
    res = UrlFetchApp.fetch(TAPI + path + '?' + q, { muteHttpExceptions: true });
  } else {
    const p = Object.assign({}, params || {}, { access_token: token });
    res = UrlFetchApp.fetch(TAPI + path, { method: 'post', payload: p, muteHttpExceptions: true });
  }
  const json = JSON.parse(res.getContentText() || '{}');
  if (res.getResponseCode() !== 200 || json.error) {
    throw new Error('스레드 오류 ' + res.getResponseCode() + ': ' + (json.error ? json.error.message : res.getContentText().slice(0, 200)));
  }
  return json;
}

function threadsUserId_() {
  const props = PropertiesService.getScriptProperties();
  let id = props.getProperty('THREADS_USER_ID');
  if (!id) { id = tcall_('get', '/me', { fields: 'id' }).id; props.setProperty('THREADS_USER_ID', id); }
  return id;
}

// 연결 확인(게시하지 않음)
function checkThreads() {
  let msg;
  try {
    const me = tcall_('get', '/me', { fields: 'id,username' });
    PropertiesService.getScriptProperties().setProperty('THREADS_USER_ID', me.id);
    msg = '스레드 연결 OK: @' + me.username;
  } catch (e) {
    msg = hasThreadsToken_() ? '스레드 연결 실패: ' + e.message : '스레드 미연결: THREADS_TOKEN 이 아직 없어요';
  }
  diagWrite_('스레드 연결', msg);
  try { SpreadsheetApp.getUi().alert(msg); } catch (e) {}
}

// 토큰 60일 만료 대비: 인스타 갱신과 함께 매주 갱신
function refreshThreadsToken_() {
  if (!hasThreadsToken_()) return;
  try {
    const res = UrlFetchApp.fetch('https://graph.threads.net/refresh_access_token?grant_type=th_refresh_token&access_token='
      + encodeURIComponent(PropertiesService.getScriptProperties().getProperty('THREADS_TOKEN').trim()), { muteHttpExceptions: true });
    const json = JSON.parse(res.getContentText() || '{}');
    if (json.access_token) PropertiesService.getScriptProperties().setProperty('THREADS_TOKEN', json.access_token);
    else Logger.log('스레드 토큰 갱신 실패: ' + res.getResponseCode());
  } catch (e) { Logger.log('스레드 토큰 갱신 오류: ' + e.message); }
}

function threadsWait_(sec) { Utilities.sleep(sec * 1000); }

// 인스타 게시 직후 호출. 결과는 스레드결과 칸, 글 ID는 스레드ID 칸.
function threadsPost_(sh, rowNo, r, no) {
  const setRes = function (v) { sh.getRange(rowNo, PCOL.THREADS_RESULT).setValue(v); };
  try {
    const text = String(r[PCOL.THREADS_TEXT - 1] || '').trim();
    if (!text) { setRes('글없음'); return; }
    if (String(r[PCOL.THREADS_ID - 1] || '').trim()) return;          // 중복 게시 방지
    if (!hasThreadsToken_()) { setRes('미연결'); return; }
    if (text.length > THREADS_MAX_CHARS) { setRes('오류: 스레드글 ' + text.length + '자 (500자 이하로)'); return; }
    setRes('진행중');
    const uid = threadsUserId_();
    const kids = imageUrls_(no).slice(0, THREADS_IMAGES).map(function (url) {
      return tcall_('post', '/' + uid + '/threads', { media_type: 'IMAGE', image_url: url, is_carousel_item: 'true' }).id;
    });
    threadsWait_(30);
    const parent = tcall_('post', '/' + uid + '/threads', { media_type: 'CAROUSEL', children: kids.join(','), text: text }).id;
    threadsWait_(30);
    const pub = tcall_('post', '/' + uid + '/threads_publish', { creation_id: parent }).id;
    sh.getRange(rowNo, PCOL.THREADS_ID).setValue(pub);
    setRes('게시 ' + Utilities.formatDate(new Date(), 'Asia/Seoul', 'MM/dd HH:mm'));
  } catch (e) {
    const msg = String((e && e.message) || e).slice(0, 200);
    setRes('오류: ' + msg);
    try {
      MailApp.sendEmail(ALERT_MAIL, '[N잡계산소] 스레드 게시 실패: ' + no + '번',
        'N잡계산소 ' + no + '번 인스타는 올라갔지만 스레드 게시에 실패했어요.\n\n오류: ' + msg + '\n\n시트 게시 탭 ' + rowNo + '행 스레드결과 칸에도 적어 뒀어요. 자동 재시도는 하지 않아요.');
    } catch (err) { Logger.log('스레드 실패 메일 오류: ' + err.message); }
  }
}

// 시트를 열 때 위쪽에 'N잡 자동화' 메뉴를 만듦
function onOpen() {
  SpreadsheetApp.getUi()
    .createMenu('N잡 자동화')
    .addItem('시트 처음 설정 (최초 1회)', 'setupNjob')
    .addItem('인스타 연결 테스트 (게시 안 함)', 'testInstagram')
    .addItem('스레드 연결 테스트 (게시 안 함)', 'checkThreads')
    .addItem('승인 글 예약시각 채우기', 'assignSchedule')
    .addItem('자동 게시 켜기 (최초 1회)', 'setupTriggers')
    .addToUi();
}
