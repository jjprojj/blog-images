// 릴스 올리기 (2027-01-01)
// '릴스' 탭에서 상태가 '승인'인 영상을 올린다. 올릴시각이 비어 있으면 승인 뒤 30분 안에 올라간다.
// 하루에 1개만, 두 번 올라가지 않게 단계마다 상태를 먼저 적는다: 승인 → 처리중 → 게시중 → 게시완료
const REEL_TAB = '릴스';
const REEL_HEAD = ['번호', '상태', '제목', '설명', '영상주소', '표지주소', '올릴시각', '게시ID', '결과', '처리번호'];

function reelDay_(d) { return Utilities.formatDate(d, 'Asia/Seoul', 'yyyy-MM-dd'); }

function setupReels() {
  const sh = thrTab_(REEL_TAB, REEL_HEAD);
  sh.getRange(2, 7, 900, 4).setNumberFormat('@');
  Logger.log('릴스 탭 준비됨');
}

function postReels_() {
  if (!PropertiesService.getScriptProperties().getProperty('IG_TOKEN')) return;
  const sh = thrSs_().getSheetByName(REEL_TAB);
  if (!sh || sh.getLastRow() < 2) return;
  const rows = sh.getRange(2, 1, sh.getLastRow() - 1, REEL_HEAD.length).getValues();
  const now = new Date(), today = reelDay_(now);
  const st = function (r) { return String(r[1]).trim(); };
  let i = rows.findIndex(function (r) { return st(r) === '처리중' && String(r[9]).trim(); });
  if (i < 0) {
    if (rows.some(function (r) { return st(r) === '게시중' || (st(r) === '게시완료' && String(r[8]).indexOf('게시 ' + today) === 0); })) return;
    i = rows.findIndex(function (r) {
      if (st(r) !== '승인' || String(r[7]).trim()) return false;
      if (!String(r[6]).trim()) return true;
      const w = thrToDate_(r[6]);
      return !!w && w.getTime() <= now.getTime();
    });
  }
  if (i < 0) return;
  const r = rows[i], n = i + 2;
  const put = function (c, v) { sh.getRange(n, c).setValue(v); };
  let stage = '준비';
  try {
    const uid = igc_('get', 'me', { fields: 'user_id' }).user_id;
    let cid = String(r[9]).trim();
    if (st(r) !== '처리중') {
      const url = String(r[4]).trim(), cover = String(r[5]).trim(), cap = String(r[3]).trim();
      if (!/^https:\/\//.test(url)) throw new Error('영상주소가 비어 있거나 잘못됐어요');
      const p = { media_type: 'REELS', video_url: url, caption: cap, share_to_feed: 'true' };
      if (cover) p.cover_url = cover;
      cid = String(igc_('post', uid + '/media', p).id);
      sh.getRange(n, 10).setNumberFormat('@').setValue(cid);
      put(2, '처리중'); put(9, '영상 처리 시작 ' + thrNow_());
      SpreadsheetApp.flush();
    }
    let code = '';
    for (let t = 0; t < 10; t++) {
      code = igc_('get', cid, { fields: 'status_code' }).status_code;
      if (code !== 'IN_PROGRESS') break;
      Utilities.sleep(10000);
    }
    if (code === 'IN_PROGRESS') return; // 다음 차례에 이어서
    if (code !== 'FINISHED') throw new Error('인스타가 영상을 받지 못했어요 (' + code + ')');
    stage = '게시';
    put(2, '게시중');
    SpreadsheetApp.flush();
    const id = igc_('post', uid + '/media_publish', { creation_id: cid }).id;
    sh.getRange(n, 8).setNumberFormat('@').setValue(String(id));
    put(2, '게시완료'); put(9, '게시 ' + thrNow_());
  } catch (e) {
    const msg = String((e && e.message) || e).slice(0, 200);
    put(2, '오류');
    put(9, (stage === '게시' ? '올리는 도중 오류. 인스타에 올라갔는지 먼저 확인: ' : '') + msg);
    thrMail_('[릴스] 올리기 오류: ' + r[2], (stage === '게시' ? '올리는 도중 오류가 나서, 실제로 올라갔는지 인스타에서 먼저 확인해 주세요.\n\n' : '') + msg + '\n\n자동으로 다시 올리지는 않아요.');
  }
}
