// nc-flow.mjs - G2, G3.1, G3.2 cho kenh "Nghi Cham" (xem 1-instructions/production-flow.md): Claude lam, ChatGPT (Codex) review, hai ben tu align; dung dung cong bang --to de chu du an duyet.
// Chay: .\nc.ps1 -Post S7 -Angle A02 -To g2   (xem nc.ps1). Chi doc repo, moi ket qua ghi vao out\<Post>-<gio>\ . Khong dang, khong len lich.
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import { spawn } from 'node:child_process';
import { pathToFileURL } from 'node:url';

const ROOT = path.join(os.homedir(), 'nc-pilot');
const REPO = path.join(ROOT, 'content-hub');
const NC = path.join(REPO, 'nghichamofficial');
const say = (...a) => console.log(...a);

// ---------------- tien ich thuan (co the test rieng) ----------------
export function parseArgs(argv) {
  const o = { post: 'S7', angle: '', campaign: 'atomic-habits', maxRev: 4, from: 'g1', to: 'g3.2', dir: '', claudeModel: 'claude-sonnet-5-5', codexEffort: 'low' };
  for (let i = 0; i < argv.length; i++) {
    const k = argv[i];
    const v = () => argv[++i];
    if (k === '--post') o.post = v();
    else if (k === '--angle') o.angle = v();
    else if (k === '--campaign') o.campaign = v();
    else if (k === '--max-rev') o.maxRev = parseInt(v(), 10);
    else if (k === '--from') o.from = v().toLowerCase();
    else if (k === '--to') o.to = v().toLowerCase();
    else if (k === '--dir') o.dir = v();
    else if (k === '--claude-model') o.claudeModel = v();
    else if (k === '--codex-effort') o.codexEffort = v();
  }
  return o;
}
export function extractJson(raw) {
  const s = raw.indexOf('{'), e = raw.lastIndexOf('}');
  if (s < 0 || e <= s) throw new Error('khong thay JSON');
  return JSON.parse(raw.slice(s, e + 1));
}
export function parseTable(md) {
  // Dinh dang moi (production-flow.md): Khung | Title chinh | Phu de | Loi doc | Mo ta anh nen | Nen | Claim. Doc theo ten cot.
  // Dinh dang cu (S1-S6): Canh | Loi doc = phu de | Tieu de | Mo ta | Claim. Van doc duoc.
  const rows = md.split(/\r?\n/).filter(l => /^\s*\|/.test(l)).map(l => l.trim().replace(/^\|/, '').replace(/\|$/, '').split('|').map(s => s.trim()));
  const head = rows.find(c => /^(khung|cảnh|canh)$/i.test(c[0] || ''));
  let ix = { vo: 1, title: 2, desc: 3, claim: 4, sub: -1, bg: -1 };
  if (head) {
    const f = re => head.findIndex(h => re.test(h));
    const m = { title: f(/title|tiêu đề/i), sub: f(/phụ đề/i), vo: f(/lời đọc/i), desc: f(/mô tả/i), bg: f(/^nền/i), claim: f(/claim/i) };
    if (m.title >= 0 && m.desc >= 0) ix = { ...ix, ...Object.fromEntries(Object.entries(m).filter(([, v]) => v >= 0)) };
  }
  return rows.filter(c => /^\d+$/.test(c[0] || '')).map(c => {
    const g = i => (i >= 0 ? c[i] : '') || '';
    const desc = g(ix.desc), vo = g(ix.vo);
    return { n: String(parseInt(c[0], 10)).padStart(2, '0'), vo, sub: g(ix.sub) || vo, title: g(ix.title), desc, bgcol: g(ix.bg), claim: g(ix.claim),
      brass: /có chấm đồng/i.test(desc) && !/không có chấm đồng/i.test(desc) };
  });
}
export function parseScenes(text) {
  const out = {};
  const re = /<<<SCENE (\d+)>>>([\s\S]*?)<<<END>>>/g; let m;
  while ((m = re.exec(text))) {
    const body = m[2]; const a = body.indexOf('<svg'); const b = body.lastIndexOf('</svg>');
    if (a >= 0 && b > a) out[String(parseInt(m[1], 10)).padStart(2, '0')] = body.slice(a, b + 6);
  }
  return out;
}
export function sections(md, nums) {
  const re = new RegExp('^## (' + nums.join('|') + ')\\.');
  return md.split(/^(?=## )/m).filter(p => re.test(p)).join('\n');
}
export function verdictOk(r) {
  for (const k of ['verdict', 'issues', 'suggested_changes', 'evidence', 'files_reviewed']) if (!(k in r)) return `thieu truong ${k}`;
  if (!['READY_FOR_OWNER', 'REVISE', 'NEEDS_OWNER'].includes(r.verdict)) return `verdict la: ${r.verdict}`;
  return '';
}
export function zoneReport(png, { n, brass }) {
  // png: {width,height,data} RGBA. Quy tac brand: vat the trong x 90-990, y 480-1100; nen khong dong; cham dong chi khi bang cho phep.
  const { width: W, height: H, data } = png; const issues = [];
  const bg = [data[0], data[1], data[2]];
  let x0 = W, y0 = H, x1 = -1, y1 = -1, brassN = 0;
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
    const i = (y * W + x) * 4; const r = data[i], g = data[i + 1], b = data[i + 2];
    if (Math.abs(r - 203) < 8 && Math.abs(g - 162) < 8 && Math.abs(b - 88) < 8) brassN++;
    if (Math.abs(r - bg[0]) > 12 || Math.abs(g - bg[1]) > 12 || Math.abs(b - bg[2]) > 12) { if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y; }
  }
  if (x1 < 0) issues.push(`canh ${n}: anh trong tron (khong co vat the)`);
  else {
    if (x0 < 90 || x1 > 990) issues.push(`canh ${n}: vat the lech ngang (x ${x0}-${x1}, can trong 90-990)`);
    const yMin = n === '01' ? 620 : 480; if (y0 < yMin || y1 > 1100) issues.push(`canh ${n}: vat the ra ngoai vung hinh chinh (y ${y0}-${y1}, can trong ${yMin}-1100${n === '01' ? '; khung dau chua cho tieu de y 300-600' : ''})`);
  }
  if (!brass && brassN > 20) issues.push(`canh ${n}: co mau dong #CBA258 (${brassN} px) nhung bang khong cho phep`);
  if (brass && brassN < 20) issues.push(`canh ${n}: bang yeu cau cham dong nhung anh khong co`);
  if (n === '01') { const hex = bg.map(v => v.toString(16).padStart(2, '0')).join(''); if (hex !== '00704a') issues.push(`canh 01: nen phai la xanh la #00704A, dang la #${hex}`); }
  return { bbox: [x0, y0, x1, y1], brassN, issues };
}

// ---------------- chay lenh ngoai ----------------
function run(cmdline, input, cwd, timeoutMs = 900000) {
  return new Promise((resolve, reject) => {
    const p = spawn(cmdline, { shell: true, cwd, windowsHide: true });
    const out = [], err = []; let done = false;
    const t = setTimeout(() => { if (!done) { p.kill(); reject(new Error('qua thoi gian: ' + cmdline.slice(0, 60))); } }, timeoutMs);
    p.stdout.on('data', d => out.push(d)); p.stderr.on('data', d => err.push(d));
    p.on('error', e => { clearTimeout(t); reject(e); });
    p.on('close', code => { done = true; clearTimeout(t); resolve({ code, stdout: Buffer.concat(out).toString('utf8'), stderr: Buffer.concat(err).toString('utf8') }); });
    if (input != null) p.stdin.write(input, 'utf8'); p.stdin.end();
  });
}
const usage = { claudeIn: 0, claudeOut: 0, claudeCalls: 0, codexTok: 0, codexCalls: 0 };
let effortFlag = '';
async function detectEffort() {
  const r = await run('claude --help', null, ROOT, 60000);
  effortFlag = /--effort/.test(r.stdout + r.stderr) ? ' --effort medium' : '';
}
async function claude(opts, instruction, input, label) {
  const payload = `${instruction}\n\n=== DU LIEU DAU VAO ===\n${input}`;
  const r = await run(`claude -p --model ${opts.claudeModel} --output-format json${effortFlag}`, payload, ROOT);
  let text = r.stdout, info = '';
  try {
    const j = JSON.parse(r.stdout);
    if (j.is_error) throw new Error('Claude bao loi: ' + (j.result || ''));
    text = j.result ?? text; const u = j.usage || {};
    const inn = (u.input_tokens || 0) + (u.cache_read_input_tokens || 0) + (u.cache_creation_input_tokens || 0);
    usage.claudeIn += inn; usage.claudeOut += u.output_tokens || 0; usage.claudeCalls++;
    info = `vao ${inn} / ra ${u.output_tokens || 0} token`;
  } catch (e) { if (String(e).includes('Claude bao loi')) throw e; if (r.code !== 0) throw new Error('claude loi: ' + r.stderr.slice(0, 300)); }
  say(`    Claude [${label}]: ${info}`);
  return text;
}
const PRE = () => `BƯỚC 0 (bắt buộc, trước khi review): repo hiện tại vừa được kéo mới nhất từ GitHub (commit ${SYNC.head}). Đọc lại ĐẦY ĐỦ từ đĩa, không dựa vào trí nhớ hay lần chạy trước, hai file: nghichamofficial/1-instructions/brand-guideline/brand-guideline.md và nghichamofficial/1-instructions/learnings/learnings.md. Mọi nhận xét phải dựa trên hai file này. Trong JSON, files_reviewed phải liệt kê hai file đó và evidence phải có một dòng ghi \"commit ${SYNC.head}\" để xác nhận đã đọc đúng bản này. Không sửa file nào.\n\n`;
async function codexReview(opts, prompt0, images, outDir, label) {
  const prompt = PRE() + prompt0;
  const rf = path.join(outDir, `review-${label}.json`), lf = path.join(outDir, `codex-${label}.log`);
  const imgs = images.map(i => `-i "${i}"`).join(' ');
  const r = await run(`codex exec --skip-git-repo-check -s read-only -c model_reasoning_effort=${opts.codexEffort} ${imgs} -o "${rf}" -`, prompt, REPO);
  fs.writeFileSync(lf, r.stdout + '\n' + r.stderr, 'utf8');
  if (!fs.existsSync(rf)) throw new Error(`Codex khong tra ket qua. Xem ${lf}`);
  const m = (r.stdout + r.stderr).match(/tokens used\s*\n?\s*([\d,\.]+)/i);
  if (m) usage.codexTok += parseInt(m[1].replace(/[,\.]/g, ''), 10) || 0;
  usage.codexCalls++;
  const rv = extractJson(fs.readFileSync(rf, 'utf8'));
  const bad = verdictOk(rv); if (bad) throw new Error('JSON review loi: ' + bad);
  const fr = JSON.stringify(rv.files_reviewed || []).toLowerCase();
  const readOk = fr.includes('brand-guideline') && fr.includes('learnings') && JSON.stringify(rv.evidence || []).includes(SYNC.head);
  if (!readOk) { rv.issues.push('CANH BAO: Codex khong xac nhan da doc ban moi nhat (thieu 2 file trong files_reviewed hoac thieu dong commit trong evidence).'); say('    CANH BAO: Codex khong xac nhan da doc 2 file quy tac.'); }
  say(`    Codex [${label}]: ${rv.verdict} (${rv.issues.length} van de; da doc quy tac: ${readOk ? 'co' : 'KHONG XAC NHAN'})`);
  fs.writeFileSync(path.join(outDir, `review-${label}-clean.json`), JSON.stringify(rv, null, 2), 'utf8');
  return rv;
}

// ---------------- dong bo GitHub (bat buoc moi lan chay) ----------------
const RULE_FILES = ['nghichamofficial/1-instructions/brand-guideline/brand-guideline.md', 'nghichamofficial/1-instructions/learnings/learnings.md'];
let SYNC = { head: '', info: '' };
async function syncRepo(dir) {
  const f = await run('git fetch --depth 1 origin main', null, REPO, 180000);
  if (f.code !== 0) throw new Error('KHONG KEO DUOC BAN MOI NHAT TU GITHUB (kiem tra mang/dang nhap git). Dung lai, khong dung ban cu.\n' + f.stderr.slice(0, 300));
  const r = await run('git reset --hard FETCH_HEAD', null, REPO, 60000);
  if (r.code !== 0) throw new Error('git reset loi: ' + r.stderr.slice(0, 300));
  const h = (await run('git log -1 --format=%h|%cI|%s', null, REPO, 30000)).stdout.trim();
  SYNC.head = h.split('|')[0];
  const lines = [`Repo vua keo tu GitHub (origin/main): commit ${h}`];
  for (const fp of RULE_FILES) {
    const l = (await run(`git log -1 --format=%h|%cI -- ${fp}`, null, REPO, 30000)).stdout.trim();
    lines.push(`${path.basename(fp)}: sua lan cuoi ${l}`);
  }
  SYNC.info = lines.join('\n');
  fs.writeFileSync(path.join(dir, 'rules-version.txt'), SYNC.info + '\n', 'utf8');
  say(SYNC.info);
}

// ---------------- ngu canh ----------------
function readIf(p) { return fs.existsSync(p) ? fs.readFileSync(p, 'utf8') : ''; }
function buildContext(opts) {
  const learn = readIf(path.join(NC, '1-instructions/learnings/learnings.md'));
  const brand = readIf(path.join(NC, '1-instructions/brand-guideline/brand-guideline.md'));
  const rules = learn;        // TOAN BO learnings.md
  const brandRules = brand;   // TOAN BO brand-guideline.md
  const audit = readIf(path.join(NC, '2-inputs/strategy/phase-2-final-audit.md'));
  const ledger = (audit.match(/### c\) [\s\S]*?(?=### d\))/) || [''])[0];
  const lib = readIf(path.join(NC, `2-inputs/${opts.campaign}/_campaign/content-angle-library.md`));
  const angleText = (lib.match(new RegExp(`\\*\\*${opts.angle} ·[\\s\\S]*?(?=\\n\\*\\*A\\d\\d ·|$)`)) || [''])[0];
  const sample = readIf(path.join(NC, `2-inputs/${opts.campaign}/S6/02-g2-script.md`)) || readIf(path.join(NC, `2-inputs/${opts.campaign}/S5/01-g1-concept-brief.md`));
  const brief = readIf(path.join(NC, `2-inputs/${opts.campaign}/${opts.post}/01-g1-concept-brief.md`));
  return { rules, brandRules, ledger, angleText, sample, brief };
}

// ---------------- G1+G2: bang duyet ----------------
const WRITE_INSTR = `Bạn là biên tập viên kịch bản cho kênh faceless "Nghĩ Chậm" (tiếng Việt, tâm lý và thói quen). Dựa vào QUY TẮC, SỔ CLAIM, ANGLE và MẪU ĐỊNH DẠNG trong dữ liệu đầu vào, hãy viết BẢNG DUYỆT (G2: script và bảng khung) cho một short mới. Nếu có BRIEF G1 đã duyệt thì bám đúng brief, không đổi hook và lời hứa.
Yêu cầu:
- 7 đến 9 cảnh, tổng dưới 60 giây khi đọc; lời đọc tự nhiên, đủ chủ ngữ. Hook 3 giây đầu rõ ràng (khoảng 10 âm tiết trở xuống).
- Mọi con số hoặc tuyên bố khoa học phải có dòng ✔ hoặc ◐ trong sổ claim và dùng đúng cách diễn đạt đã ghi; dòng ✘ hoặc không có trong sổ thì không dùng. Tuân các điều đã chốt ở mục 9 của quy tắc.
- Bảng markdown có đúng các cột: Khung | Title chính | Phụ đề | Lời đọc | Mô tả ảnh nền (Claude vẽ SVG) | Nền | Claim. Title chính là chữ lớn trên màn hình (tối đa 3 dòng). Phụ đề là chữ nhỏ bên dưới, thường là lời đọc rút gọn (tối đa 2 dòng). Cột Nền là một màu thương hiệu (khung 1: xanh lá #00704A). Sau bảng ghi đúng một dòng: Tổng số khung: N.
- Cột mô tả ảnh: một vật thể phẳng đơn giản mỗi cảnh, không chữ, số, logo; ghi vật thể, bảng màu thương hiệu, nền (cảnh 1 luôn nền xanh lá #00704A), vật thể nằm trong x 90–990, y 480–1100; ghi rõ "Có chấm đồng" hay "Không chấm đồng" (chấm đồng tối đa một cảnh, ở khoảnh khắc lật niềm tin).
- Trước bảng: dòng lời hứa, dòng hook caption IN HOA, ước tính thời lượng và cách tính. Sau bảng: mục "Giới hạn và nguồn" 2 đến 3 dòng.
Chỉ trả về nội dung markdown, không giải thích, không dùng công cụ.`;
const REVIEW_G2 = `Bạn là reviewer độc lập cho kênh "Nghĩ Chậm". Bên dưới là QUY TẮC, SỔ CLAIM, ANGLE và BẢNG DUYỆT cần review.
Kiểm tra: (1) tuân quy tắc script (hook 3 giây đầu, tự nhiên khi đọc to, đủ chủ ngữ, short dưới 60 giây, ước tính thời lượng hợp lý); (2) từng claim có dòng ✔ hoặc ◐ trong sổ claim và dùng đúng cách diễn đạt đã ghi; (3) mô tả ảnh không có chữ, số, logo, đúng bảng màu, vật thể trong vùng x 90–990, y 480–1100, cảnh 1 nền xanh lá, chấm đồng tối đa một cảnh; (4) không vi phạm điều đã chốt ở mục 9; (5) bảng đủ cột Khung, Title chính, Phụ đề, Lời đọc, Mô tả ảnh nền, Nền, Claim và có dòng Tổng số khung khớp số dòng.
Claim thuộc dòng ✘ hoặc không có trong sổ claim thì verdict phải là NEEDS_OWNER. Chỉ báo lỗi khi vi phạm quy tắc thật sự và dẫn chứng cụ thể; không bịa lỗi.
Chỉ trả về MỘT khối JSON hợp lệ, không thêm chữ nào khác:
{"verdict":"READY_FOR_OWNER hoặc REVISE hoặc NEEDS_OWNER","issues":[],"suggested_changes":[],"evidence":[],"files_reviewed":[]}
Ngoài hai file quy tắc ở BƯỚC 0, chỉ dùng nội dung bên dưới.`;
async function gateG2(opts, ctx, dir) {
  say('[G1-G2] Claude dang viet bang duyet...');
  const base = `=== PHIEN BAN QUY TAC ===\n${SYNC.info}\n\n=== BRAND-GUIDELINE (TOAN VAN) ===\n${ctx.brandRules}\n\n=== LEARNINGS (TOAN VAN) ===\n${ctx.rules}\n\n=== SO CLAIM ===\n${ctx.ledger}\n\n=== ANGLE ${opts.angle} ===\n${ctx.angleText}\n\n=== MAU DINH DANG (bai truoc) ===\n${ctx.sample}${ctx.brief ? '\n\n=== BRIEF G1 DA DUYET (bam theo, khong doi hook va loi hua) ===\n' + ctx.brief : ''}`;
  if (!ctx.angleText || !ctx.ledger || !ctx.rules) throw new Error('Khong trich duoc quy tac, so claim hoac angle. Kiem tra --angle va repo.');
  let table = await claude(opts, WRITE_INSTR, base, 'viet');
  fs.writeFileSync(path.join(dir, 'g2-v1.md'), table, 'utf8');
  let round = 1, rv = await codexReview(opts, `${REVIEW_G2}\n\n${base}\n\n=== BANG DUYET (vong 1) ===\n${table}`, [], dir, 'g2-1');
  while (rv.verdict === 'REVISE' && round <= opts.maxRev) {
    say(`[G2 sua ${round}] Claude sua theo gop y...`);
    const instr = 'Sửa BẢNG DUYỆT theo các góp ý hợp lý của reviewer. Góp ý trái quy tắc kênh thì bỏ qua. Giữ nguyên angle, cột, giọng tự nhiên, short dưới 60 giây. Chỉ trả về bảng duyệt markdown đầy đủ đã sửa, không giải thích, không dùng công cụ.';
    table = await claude(opts, instr, `=== BRAND-GUIDELINE ===\n${ctx.brandRules}\n\n=== LEARNINGS ===\n${ctx.rules}\n${ctx.ledger}\n\n=== BANG HIEN TAI ===\n${table}\n\n=== GOP Y REVIEWER ===\n${JSON.stringify(rv, null, 2)}`, `sua ${round}`);
    fs.writeFileSync(path.join(dir, `g2-v${round + 1}.md`), table, 'utf8');
    round++;
    rv = await codexReview(opts, `${REVIEW_G2}\n\n${base}\n\n=== BANG DUYET (vong ${round}) ===\n${table}`, [], dir, `g2-${round}`);
  }
  fs.writeFileSync(path.join(dir, 'g2-FINAL.md'), table, 'utf8');
  return { table, verdict: rv.verdict, issues: rv.issues, rounds: round };
}

// ---------------- G3: anh nen (Claude ve SVG) ----------------
const SVG_INSTR = `Bạn là họa sĩ minh họa phẳng (flat vector) cho kênh "Nghĩ Chậm". Vẽ ảnh nền SVG cho TỪNG cảnh trong BẢNG DUYỆT, đúng cột "Mô tả ảnh nền".
Quy tắc cứng:
- Mỗi ảnh là một <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920" width="1080" height="1920"> với nền phủ kín bằng <rect> đúng màu mô tả. KHÔNG có chữ, số, logo, thẻ <text>.
- Bảng màu duy nhất: xanh lá #00704A, xanh rừng #1E3932, bạc hà #D4E9E2, kem #F2F0EB, trắng #FFFFFF, đồng #CBA258 (chỉ cảnh bảng cho phép, chỉ một chấm nhỏ); được dùng thêm tối đa 1–2 sắc tối hơn/nhạt hơn của các màu này cho chiều sâu.
- Nét phẳng, hình khối đơn giản, không gradient, không bóng đổ nặng, không khuôn mặt. Vật thể nằm TRỌN trong x 90–990, y 480–1100; ngoài vùng đó chỉ là nền phẳng. Không vật thể nào chạm hoặc bị cắt ở mép vùng.
- Mỗi cảnh một hình đơn giản đúng ý mô tả, cân đối, dễ nhận ra. Dùng đường cong mượt, góc bo tròn nhẹ, bóng nhạt dạng elip phẳng dưới vật thể nếu hợp.
Định dạng trả về, đúng như sau cho mỗi cảnh, không thêm gì khác:
<<<SCENE 01>>>
<svg ...>...</svg>
<<<END>>>
Không dùng công cụ, không giải thích.`;
async function loadPng(buf) { const { PNG } = await import('pngjs'); return PNG.sync.read(buf); }
async function rasterize(svg) { const { Resvg } = await import('@resvg/resvg-js'); return Buffer.from(new Resvg(svg, { fitTo: { mode: 'width', value: 1080 } }).render().asPng()); }
async function contactSheet(files, outFile, cols = 4) {
  const { PNG } = await import('pngjs');
  const tw = 270, th = 480, rows = Math.ceil(files.length / cols), gap = 4;
  const sheet = new PNG({ width: cols * (tw + gap), height: rows * (th + gap) }); sheet.data.fill(255);
  for (let k = 0; k < files.length; k++) {
    const im = PNG.sync.read(fs.readFileSync(files[k]));
    const ox = (k % cols) * (tw + gap), oy = Math.floor(k / cols) * (th + gap);
    for (let y = 0; y < th; y++) for (let x = 0; x < tw; x++) {
      let r = 0, g = 0, b = 0;
      for (let dy = 0; dy < 4; dy++) for (let dx = 0; dx < 4; dx++) { const i = ((y * 4 + dy) * im.width + (x * 4 + dx)) * 4; r += im.data[i]; g += im.data[i + 1]; b += im.data[i + 2]; }
      const o = ((oy + y) * sheet.width + ox + x) * 4; sheet.data[o] = r / 16; sheet.data[o + 1] = g / 16; sheet.data[o + 2] = b / 16; sheet.data[o + 3] = 255;
    }
  }
  fs.writeFileSync(outFile, PNG.sync.write(sheet));
}
async function buildImages(scenes, svgs, dir) {
  const bgDir = path.join(dir, 'bg'); fs.mkdirSync(path.join(bgDir, 'svg'), { recursive: true });
  const issues = [], files = [];
  for (const s of scenes) {
    const svg = svgs[s.n]; if (!svg) { issues.push(`canh ${s.n}: thieu SVG`); continue; }
    fs.writeFileSync(path.join(bgDir, 'svg', `s_${s.n}.svg`), svg, 'utf8');
    let buf; try { buf = await rasterize(svg); } catch (e) { issues.push(`canh ${s.n}: SVG loi, khong ve duoc (${String(e).slice(0, 80)})`); continue; }
    const f = path.join(bgDir, `s_${s.n}.png`);
    const hx = (String(s.bgcol || '').match(/#[0-9a-fA-F]{6}/) || [])[0];
    if (hx) { // ep nen ve dung ma hex cua bang G2 (sai so <= 12 moi kenh), do 5 diem
      const im = await loadPng(buf), T = [1, 3, 5].map(k => parseInt(hx.slice(k, k + 2), 16)), d = im.data, b0 = [d[0], d[1], d[2]];
      if (b0.every((v, k) => Math.abs(v - T[k]) <= 12)) {
        for (let i = 0; i < d.length; i += 4) if (Math.abs(d[i] - b0[0]) <= 12 && Math.abs(d[i + 1] - b0[1]) <= 12 && Math.abs(d[i + 2] - b0[2]) <= 12) { d[i] = T[0]; d[i + 1] = T[1]; d[i + 2] = T[2]; }
        const { PNG } = await import('pngjs'); buf = PNG.sync.write(im);
      } else issues.push(`canh ${s.n}: mau nen ${'#' + b0.map(v => v.toString(16).padStart(2, '0')).join('')} lech xa ma bang ${hx}`);
    }
    fs.writeFileSync(f, buf); files.push(f);
    if (/<text[\s>]/i.test(svg)) issues.push(`canh ${s.n}: SVG co the <text> (khong duoc co chu)`);
    issues.push(...zoneReport(await loadPng(buf), s).issues);
  }
  if (files.length === scenes.length) await contactSheet(files, path.join(dir, 'bg-sheet.png'));
  return { files, issues };
}
const REVIEW_G3 = `Bạn là reviewer độc lập (nhìn ảnh) cho kênh "Nghĩ Chậm". Ảnh đính kèm là bảng tổng hợp các ảnh nền (hàng trên cảnh 1–4, hàng dưới cảnh 5–8, nếu có nhiều hơn thì xếp tiếp). Bên dưới là QUY TẮC HÌNH, BẢNG DUYỆT (cột mô tả ảnh) và BÁO CÁO KIỂM TRA MÁY (kích thước vùng, màu đồng).
Kiểm tra từng cảnh: (1) ảnh có đúng vật thể và ý của mô tả không, có dễ nhận ra không (hình méo, vô nghĩa thì báo); (2) nét phẳng, đúng bảng màu, không chữ/số/logo; (3) vật thể nằm trong vùng giữa, bố cục cân đối, vùng tiêu đề và phụ đề phía trên và dưới để trống; (4) các cảnh đủ nhất quán phong cách với nhau và với thương hiệu. Báo cáo kiểm tra máy là sự thật đo được, không tranh cãi lại.
Chỉ báo lỗi cụ thể, ghi rõ số cảnh và cách sửa; không bịa lỗi. Chỉ trả về MỘT khối JSON hợp lệ:
{"verdict":"READY_FOR_OWNER hoặc REVISE hoặc NEEDS_OWNER","issues":[],"suggested_changes":[],"evidence":[],"files_reviewed":[]}`;
async function gateG3(opts, ctx, scenes, table, dir) {
  say('[G3.1] Claude dang ve anh nen (SVG)...');
  const exDir = path.join(NC, `2-inputs/${opts.campaign}/S6/bg/svg`);
  const examples = ['s6_06.svg', 's6_07.svg'].map(f => readIf(path.join(exDir, f))).filter(Boolean).map((s, i) => `--- Ví dụ phong cách ${i + 1} ---\n${s}`).join('\n');
  const guide = `=== BRAND-GUIDELINE (TOAN VAN) ===\n${ctx.brandRules}\n\n=== LEARNINGS (TOAN VAN) ===\n${ctx.rules}\n\n=== BANG DUYET ===\n${table}\n\n${examples}`;
  let svgs = parseScenes(await claude(opts, SVG_INSTR, guide, 'g3 ve'));
  for (const s of scenes) if (!svgs[s.n]) throw new Error(`Claude khong tra SVG cho canh ${s.n}. Chay lai.`);
  let round = 0, built, rv;
  while (true) {
    built = await buildImages(scenes, svgs, dir);
    say(`    Kiem tra may: ${built.issues.length ? built.issues.length + ' van de' : 'dat'}`);
    const report = built.issues.length ? built.issues.join('\n') : 'Tất cả ảnh đạt kiểm tra máy (vùng, màu đồng, nền cảnh 1).';
    const prompt = `${REVIEW_G3}\n\n=== QUY TAC HINH ===\n${ctx.brandRules}\n\n=== BANG DUYET ===\n${table}\n\n=== BAO CAO KIEM TRA MAY (vong ${round + 1}) ===\n${report}`;
    const sheet = path.join(dir, 'bg-sheet.png');
    if (!fs.existsSync(sheet)) throw new Error('Khong tao duoc bang tong hop anh (co canh loi):\n' + built.issues.join('\n'));
    rv = await codexReview(opts, prompt, [sheet], dir, `g3-${round + 1}`);
    const mech = built.issues.length > 0;
    if ((rv.verdict === 'REVISE' || mech) && round < opts.maxRev) {
      round++; say(`[G3.1 sua ${round}] Claude sua anh...`);
      const cur = scenes.map(s => `<<<SCENE ${s.n}>>>\n${svgs[s.n]}\n<<<END>>>`).join('\n');
      const instr = SVG_INSTR + '\nLần này là SỬA: chỉ trả về các cảnh bạn thay đổi theo góp ý (cùng định dạng). Cảnh không đổi thì không trả về.';
      const fixes = parseScenes(await claude(opts, instr, `${guide}\n\n=== SVG HIEN TAI ===\n${cur}\n\n=== BAO CAO KIEM TRA MAY ===\n${report}\n\n=== GOP Y REVIEWER ===\n${JSON.stringify(rv, null, 2)}`, `g3 sua ${round}`));
      Object.assign(svgs, fixes);
      continue;
    }
    break;
  }
  const verdict = built.issues.length ? 'NEEDS_OWNER (kiem tra may con loi)' : (rv.verdict === 'REVISE' ? 'NEEDS_OWNER (het luot sua)' : rv.verdict);
  return { verdict, issues: [...built.issues, ...(rv.issues || [])], rounds: round + 1 };
}

// ---------------- G4: khung hinh (chu + logo) ----------------
const FOREST = '#1E3932', WHITE = '#FFFFFF';
const RING = '<svg width="76" height="76" viewBox="0 0 600 600" style="display:block;flex:none"><path d="M300 50 A250 250 0 1 1 117.2 129.5" fill="none" stroke="currentColor" stroke-width="54" stroke-linecap="round"/><circle cx="117.2" cy="129.5" r="54" fill="#CBA258"/></svg>';
const nb = t => { const p = t.trim().split(/\s+/); if (p.length < 2) return t; const last = p.pop(); return p.join(' ') + '&nbsp;' + last; };
const esc = t => t.replace(/&/g, '&amp;').replace(/</g, '&lt;');
function frameHtml(s, bgB64, dark, last, o) {
  const fg = dark ? WHITE : FOREST;
  const [sb, sf] = dark ? ['rgba(255,255,255,.94)', FOREST] : ['rgba(30,57,50,.92)', WHITE];
  const first = o.first, subH = last ? 300 : 380;
  const tTop = first ? 360 : 200, tH = first ? 260 : 280, lgTop = first ? 300 : 100;
  const logoTop = last ? '' : `<div class="logo" style="position:absolute;right:100px;top:${lgTop}px;font-size:40px;gap:14px">${RING.replace('width="76" height="76"', 'width="46" height="46"')}<span><b>nghĩ</b> <i>chậm</i></span></div>`;
  const logoBig = last ? `<div class="logo" style="position:absolute;left:0;right:0;top:1450px;display:flex;justify-content:center;font-size:64px">${RING}<span><b>nghĩ</b> <i>chậm</i></span></div>` : '';
  return `<div class="f" style="background:url(data:image/png;base64,${bgB64}) center/cover;color:${fg}">
<div style="position:absolute;left:100px;right:100px;top:${tTop}px;height:${tH}px;display:flex;align-items:center"><div id="t" style="font-size:${o.size || 80}px;font-weight:700;line-height:1.15;letter-spacing:-1px">${nb(esc(o.title ?? s.title))}</div></div>
${logoTop}${logoBig}
<div style="position:absolute;left:100px;right:100px;top:1100px;height:${subH}px;display:flex;align-items:center;justify-content:center"><span id="u" style="background:${sb};color:${sf};font-weight:600;font-size:50px;line-height:1.32;padding:22px 36px;border-radius:26px;text-align:center">${nb(esc(s.sub || s.vo))}</span></div></div>`;
}
const CSS = b64 => `@font-face{font-family:M;src:url(data:font/ttf;base64,${b64});font-weight:100 900}*{margin:0;box-sizing:border-box}html,body{width:100%;height:100%}body{font-family:M;overflow:hidden;-webkit-font-smoothing:antialiased}.f{width:100%;height:100%;position:relative;overflow:hidden}.logo{display:flex;align-items:center;gap:22px;letter-spacing:.5px}.logo b{font-weight:600}.logo i{font-style:normal;font-weight:300}`;
async function buildFrames(scenes, dir, overrides) {
  const { chromium } = await import('playwright-core');
  let browser; try { browser = await chromium.launch({ channel: 'msedge' }); } catch { browser = await chromium.launch({ channel: 'chrome' }); }
  const font = fs.readFileSync(path.join(REPO, '.github/scripts/render/fonts/Montserrat-VF.ttf')).toString('base64');
  const fd = path.join(dir, 'frames'); fs.mkdirSync(fd, { recursive: true });
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
  const issues = [], files = [];
  for (const s of scenes) {
    const png = fs.readFileSync(path.join(dir, 'bg', `s_${s.n}.png`));
    const im = await loadPng(png); const lum = (0.2126 * im.data[0] + 0.7152 * im.data[1] + 0.0722 * im.data[2]) / 255;
    const last = s.n === scenes[scenes.length - 1].n; const o = { ...(overrides[s.n] || {}), first: s === scenes[0] }; const tMax = o.first ? 260 : 280;
    await page.setContent(`<html><head><style>${CSS(font)}</style></head><body>${frameHtml(s, png.toString('base64'), lum < 0.45, last, o)}</body></html>`);
    await page.evaluate(() => document.fonts.ready);
    const m = await page.evaluate(([subMax, tMax]) => {
      const t = document.getElementById('t'), u = document.getElementById('u');
      let size = parseFloat(getComputedStyle(t).fontSize); while (t.offsetHeight > tMax && size > 60) { size -= 2; t.style.fontSize = size + 'px'; }
      const lines = Math.round(t.offsetHeight / (size * 1.15));
      const ub = u.getBoundingClientRect(), tb = t.getBoundingClientRect();
      return { size, titleH: t.offsetHeight, lines, subH: u.offsetHeight, subMax, tTop: tb.top, subBottom: ub.bottom };
    }, [last ? 300 : 380, tMax]);
    if (m.titleH > tMax) issues.push(`canh ${s.n}: tieu de van tran vung (${m.titleH}px > ${tMax}) du da giam co chu`);
    if (o.first && (m.tTop < 300 || m.subBottom > 1500)) issues.push(`canh ${s.n}: khung dau co chu ngoai vung an toan bia 3:4 (y 300-1500): tieu de ${Math.round(m.tTop)}, phu de ket thuc ${Math.round(m.subBottom)}`);
    if (m.lines > 3) issues.push(`canh ${s.n}: tieu de ${m.lines} dong (toi da 3)`);
    if (m.size < 72) issues.push(`canh ${s.n}: co chu tieu de ${m.size}px nho; nen rut gon tieu de`);
    if (m.subH > m.subMax) issues.push(`canh ${s.n}: phu de tran vung (${m.subH}px > ${m.subMax})`);
    const f = path.join(fd, `${s.n}.png`); await page.screenshot({ path: f }); files.push(f);
    if (o.first) { // xem truoc bia TikTok: cat 3:4 giua (y 240-1680)
      const { PNG } = await import('pngjs'); const im = PNG.sync.read(fs.readFileSync(f)), c = new PNG({ width: 1080, height: 1440 });
      PNG.bitblt(im, c, 0, 240, 1080, 1440, 0, 0); fs.writeFileSync(path.join(dir, 'cover-3x4-preview.png'), PNG.sync.write(c));
    }
    s.titleSize = m.size;
  }
  await browser.close();
  await contactSheet(files, path.join(dir, 'frames-sheet.png'));
  return { files, issues };
}
const REVIEW_G4 = `Bạn là reviewer độc lập (nhìn ảnh) cho kênh "Nghĩ Chậm". Ảnh đính kèm là bảng tổng hợp các khung hình short đã lắp chữ và logo. Bên dưới là QUY TẮC HÌNH, BẢNG LỜI ĐỌC/TIÊU ĐỀ và BÁO CÁO KIỂM TRA MÁY.
Kiểm tra từng khung: (1) tiêu đề đọc được, tối đa 3 dòng, không đè lên hình hay logo, cách mép trái/phải ≥ 100 px; (2) logo nhỏ ở góc trên phải mọi khung trừ khung cuối; khung cuối có logo lớn ở dưới; (3) phụ đề đọc được, nằm vùng dưới, không đè hình; (4) chữ đủ tương phản với nền; (5) tiêu đề đúng ý lời đọc. Báo cáo máy là sự thật đo được.
Chỉ báo lỗi cụ thể, ghi số cảnh và cách sửa (chỉ được đề nghị rút gọn tiêu đề hoặc đổi cỡ chữ; không đổi lời đọc). Không bịa lỗi. Chỉ trả về MỘT khối JSON hợp lệ:
{"verdict":"READY_FOR_OWNER hoặc REVISE hoặc NEEDS_OWNER","issues":[],"suggested_changes":[],"evidence":[],"files_reviewed":[]}`;
async function gateG4(opts, ctx, scenes, dir) {
  say('[G3.2] Dang lap chu va logo vao khung...');
  const overrides = {}; let round = 0, built, rv;
  while (true) {
    built = await buildFrames(scenes, dir, overrides);
    const report = built.issues.length ? built.issues.join('\n') : 'Tất cả khung đạt kiểm tra máy.';
    const tbl = scenes.map(s => `Cảnh ${s.n} | tiêu đề: ${overrides[s.n]?.title ?? s.title} | lời đọc = phụ đề: ${s.vo}`).join('\n');
    rv = await codexReview(opts, `${REVIEW_G4}\n\n=== QUY TAC HINH ===\n${ctx.brandRules}\n\n=== BANG ===\n${tbl}\n\n=== BAO CAO KIEM TRA MAY (vong ${round + 1}) ===\n${report}`, [path.join(dir, 'frames-sheet.png')], dir, `g4-${round + 1}`);
    if ((rv.verdict === 'REVISE' || built.issues.length) && round < opts.maxRev) {
      round++; say(`[G3.2 sua ${round}] Claude chinh tieu de/co chu...`);
      const instr = 'Dựa vào góp ý và báo cáo, trả về MỘT khối JSON duy nhất: {"01":{"title":"tiêu đề mới IN HOA, ngắn hơn","size":76}, ...} chỉ cho các cảnh cần sửa. Chỉ sửa tiêu đề trên màn hình hoặc cỡ chữ (60–90); KHÔNG đổi lời đọc. Tiêu đề phải giữ đúng ý lời đọc và quy tắc claim. Không dùng công cụ, không giải thích.';
      try {
        const j = extractJson(await claude(opts, instr, `=== QUY TAC HINH ===\n${ctx.brandRules}\n\n=== CAC CANH ===\n${scenes.map(s => `Cảnh ${s.n}: tiêu đề "${overrides[s.n]?.title ?? s.title}" | lời đọc: ${s.vo}`).join('\n')}\n\n=== BAO CAO MAY ===\n${report}\n\n=== GOP Y ===\n${JSON.stringify(rv, null, 2)}`, `g4 sua ${round}`));
        for (const [k, v] of Object.entries(j)) overrides[k.padStart(2, '0')] = { ...(overrides[k.padStart(2, '0')] || {}), ...v };
      } catch (e) { say('    Claude khong tra JSON hop le, giu nguyen khung.'); break; }
      continue;
    }
    break;
  }
  const verdict = built.issues.length ? 'NEEDS_OWNER (kiem tra may con loi)' : (rv.verdict === 'REVISE' ? 'NEEDS_OWNER (het luot sua)' : rv.verdict);
  return { verdict, issues: [...built.issues, ...(rv.issues || [])], overrides };
}

// ---------------- Goi duyet cho chu du an ----------------
function writePackage(opts, dir, scenes, res) {
  const vs = scenes.map(s => s.vo).join('\n\n');
  fs.writeFileSync(path.join(dir, 'voice-script.txt'), vs, 'utf8');
  const rows = scenes.map(s => `<tr><td><img src="frames/${s.n}.png" width="200"></td><td>${s.n}</td><td>${esc(res.overrides?.[s.n]?.title ?? s.title)}</td><td>${esc(s.vo)}</td><td>${esc(s.claim)}</td></tr>`).join('');
  const gate = (n, r) => `<li><b>${n}:</b> ${esc(r.verdict)}${r.issues?.length ? '<ul>' + r.issues.map(i => `<li>${esc(String(i))}</li>`).join('') + '</ul>' : ''}</li>`;
  const html = `<html><head><meta charset="utf-8"><title>${opts.post} goi duyet</title><style>body{font-family:Segoe UI,Arial;max-width:1200px;margin:24px auto;padding:0 16px}table{border-collapse:collapse;width:100%}td,th{border:1px solid #bbb;padding:8px;vertical-align:top;font-size:14px}th{background:#D4E9E2}h1,h2{color:#1E3932}</style></head><body>
<h1>${opts.post} (angle ${opts.angle}) - goi duyet</h1>
<pre>${esc(SYNC.info)}</pre>
<p><b>Ket luan cua hai AI chi la qua checklist, chua phai ban da duyet.</b> Duyet xong, noi "duyet" voi Claude trong chat.</p>
<ul>${gate('G1-G2 kich ban', res.g2)}${gate('G3.1 anh nen', res.g3)}${gate('G3.2 khung hinh', res.g4)}</ul>
<table><tr><th>Khung</th><th>Canh</th><th>Tieu de tren man hinh</th><th>Loi doc = phu de</th><th>Claim</th></tr>${rows}</table></body></html>`;
  const f = path.join(dir, 'GOI-DUYET.html'); fs.writeFileSync(f, html, 'utf8'); return f;
}

// ---------------- main ----------------
async function main() {
  const opts = parseArgs(process.argv.slice(2));
  if (!opts.angle && opts.from === 'g1') { say('Thieu --angle (vi du A02).'); process.exit(1); }
  const stamp = new Date().toISOString().replace(/[-:T]/g, '').slice(0, 13);
  const dir = opts.dir ? path.resolve(opts.dir) : path.join(ROOT, 'out', `${opts.post}-${stamp}`);
  fs.mkdirSync(dir, { recursive: true });
  await syncRepo(dir);
  await detectEffort();
  say(`== ${opts.post} (angle ${opts.angle}) | Claude ${opts.claudeModel}, Codex ${opts.codexEffort}, toi da ${opts.maxRev} luot sua moi cong ==`);
  const ctx = buildContext(opts);
  const res = {};
  let table;
  const STOP = { 'g2': 1, 'g3.1': 2, 'g3.2': 3 }, stopAt = STOP[opts.to];
  if (!stopAt) throw new Error('--to phai la g2, g3.1 hoac g3.2');
  if (opts.from === 'g1') { res.g2 = await gateG2(opts, ctx, dir); table = res.g2.table; }
  else { table = readIf(path.join(dir, 'g2-FINAL.md')); if (!table) throw new Error('Khong co g2-FINAL.md trong --dir'); res.g2 = { verdict: '(dung ban G2 co san)', issues: [] }; }
  const scenes = parseTable(table);
  if (scenes.length < 5) throw new Error(`Bang duyet chi parse duoc ${scenes.length} canh. Xem ${path.join(dir, 'g2-FINAL.md')}`);
  if (res.g2.verdict === 'NEEDS_OWNER') { say('G2 can chu du an xem truoc (NEEDS_OWNER). Dung lai o day.'); say('Xem: ' + path.join(dir, 'g2-FINAL.md')); return; }
  if (stopAt === 1) { say(`\nDUNG SAU G2 (--to g2). Ket luan: ${res.g2.verdict}. Duyet bang tai: ${path.join(dir, 'g2-FINAL.md')}`); say(`Duyet xong chay tiep: .\\nc.ps1 -Post ${opts.post} -From g3 -Dir "${dir}"`); return; }
  if (opts.from !== 'g3.2') {
    res.g3 = await gateG3(opts, ctx, scenes, table, dir);
    if (stopAt === 2) { say(`\nDUNG SAU G3.1 (--to g3.1). Ket luan: ${res.g3.verdict}. Anh nen o ${path.join(dir, 'bg')}`); say(`Chay tiep: .\\nc.ps1 -Post ${opts.post} -From g3.2 -Dir "${dir}"`); return; }
  } else { res.g3 = { verdict: '(dung anh nen co san)', issues: [] }; }
  res.g4 = await gateG4(opts, ctx, scenes, dir);
  const f = writePackage(opts, dir, scenes, { ...res, overrides: res.g4.overrides });
  fs.writeFileSync(path.join(dir, 'tong-ket.json'), JSON.stringify({ post: opts.post, angle: opts.angle, g2: res.g2.verdict, g3_1: res.g3.verdict, g3_2: res.g4.verdict, usage }, null, 2), 'utf8');
  say('\nXONG. Ket luan: G2 ' + res.g2.verdict + ' | G3.1 ' + res.g3.verdict + ' | G3.2 ' + res.g4.verdict);
  say(`Token: Claude ${usage.claudeCalls} luot (vao ${usage.claudeIn} / ra ${usage.claudeOut}); Codex ${usage.codexCalls} luot (~${usage.codexTok} token)`);
  say('Goi duyet: ' + f);
  await run(`start "" "${f}"`, null, ROOT, 20000).catch(() => {});
}
if (import.meta.url === pathToFileURL(process.argv[1] || '').href) main().catch(e => { console.error('LOI: ' + (e.message || e)); process.exit(1); });
