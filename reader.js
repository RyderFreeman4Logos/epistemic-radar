'use strict';
const $ = selector => document.querySelector(selector);
const feed = $('#feed');
const project = 'https://github.com/RyderFreeman4Logos/epistemic-radar';
const validKey = /^[a-f0-9]{32}(?:[a-f0-9]{32})?$/;

function item(tag, text, className) {
  const node = document.createElement(tag);
  if (text) node.textContent = text;
  if (className) node.className = className;
  return node;
}

function link(label, href) {
  const a = item('a', label);
  a.href = href;
  return a;
}

async function read(path) {
  const response = await fetch(path, {redirect:'error',cache:'no-cache'});
  if (!response.ok) throw Error('存档暂时不可用，请稍后刷新。');
  return response;
}

function entries(tsv) {
  return tsv.trimEnd().split('\n').filter(Boolean).map(line => {
    const [key,path,digest] = line.split('\t');
    if (!validKey.test(key) || !/^captures\/[^/]+\//.test(path) ||
        !/^[a-f0-9]{64}$/.test(digest) || path.split('/').includes('..'))
      throw Error('索引校验失败。');
    const title = path.split('/')[2].replace(/--[0-9a-f]{16}(?:\.md)?$/, '');
    return {key,path,title,digest};
  });
}

function directory(rows) {
  document.title = '讨论目录 · Epistemic Radar';
  $('#title').textContent = '讨论目录';
  const search = $('#search');
  search.hidden = false;
  const draw = () => {
    const query = search.value.trim().toLowerCase();
    const matches = rows.filter(x => (x.title+' '+x.key).toLowerCase().includes(query));
    $('#status').textContent = matches.length + ' 份讨论';
    feed.replaceChildren();
    let shown = 0;
    const more = item('button','继续加载');
    more.onclick = () => {
      more.remove();
      for (const {key,title} of matches.slice(shown,shown+40)) {
        const a = link('', '?tsv=captures/lookup-'+key.slice(0,2)+'.tsv&key='+key);
        a.className = 'index-link';
        a.append(item('small',key.slice(0,12)),item('b',title));
        feed.append(a);
        shown++;
      }
      if (shown < matches.length) feed.append(more);
    };
    more.click();
  };
  search.oninput = draw;
  draw();
}

// Untrusted Markdown never becomes HTML. Only inline raster images load automatically.
function prose(text) {
  const div = item('div', '', 'body');
  const pattern = /!\[([^\]\n]{0,500})\]\((data:image\/(?:png|jpeg|gif|webp);base64,[A-Za-z0-9+/=]+)\)|\[([^\]\n]{1,150})\]\((#tweet-\d+|https?:\/\/[^)\s<>]+)\)|https?:\/\/[^\s<>"'）。，、]+|^(?:>+ )?\*\*((?:Quoted|Retweeted|Linked) reply chain [^\n]+?)\*\*$/gim;
  let offset = 0;
  for (const m of text.matchAll(pattern)) {
    div.append(text.slice(offset,m.index));
    if (m[2]) {
      const img = item('img');
      img.alt = m[1] || '原帖配图';
      img.loading = 'lazy';
      img.src = m[2];
      div.append(img);
    } else if (m[4]) div.append(link(m[3],m[4]));
    else if (m[5]) div.append(item('strong',m[5],'relation'));
    else div.append(link(m[0],m[0]));
    offset = m.index + m[0].length;
  }
  div.append(text.slice(offset));
  return div;
}

function posts(markdown) {
  const lines = markdown.replaceAll('\r\n','\n').split('\n');
  const sections = [];
  const heading = /^(?:(>+) )?(?:#{3,4} (?:<a id="tweet-\d+"><\/a>)?([TQL]\d+)|# Post by|## (Quoted|Retweeted|Linked) post by) @(\w*) \((.*)\)$/;
  lines.forEach((line,i) => {
    const m = heading.exec(line);
    if (!m) return;
    const q = m[1] || '';
    const id = lines[i+2]?.replace(/^>+ /,'').match(/^- ID:\s+\x60?(\d{1,30})\x60?\s*$/);
    if (lines[i+1] !== q || !id) return;
    sections.push({i,id:id[1],prefix:q,depth:q.length || (m[3] ? 1 : 0),
      number:m[2] || m[3] || '原帖',user:m[4],name:m[5]});
  });
  if (!sections.length) {
    feed.append(prose(markdown));
    return;
  }
  $('nav').hidden = false;
  const note = item('details');
  note.append(item('summary','原始说明'),prose(lines.slice(0,sections[0].i).join('\n').trim()));
  if (sections[0].i) feed.append(note);
  const stack = [];
  const main = sections.filter(s => !s.depth).length;
  $('#status').textContent = main+' 条主线　'+(sections.length-main)+' 条嵌套内容　'+
      new Set(sections.map(s=>s.id)).size+' 个帖子 ID';
  for (const [n,s] of sections.entries()) {
    const post = item('details','','post');
    const anchor = 'tweet-'+s.id;
    post.id = document.getElementById(anchor) ? anchor+'-'+n : anchor;
    post.open = true;
    const label = item('summary');
    label.append(item('b','@'+s.user), item('span',s.name), item('small',s.number));
    const prefix = s.prefix;
    const content = lines.slice(s.i+3,sections[n+1]?.i).map(line =>
      prefix && line.startsWith(prefix) ? line.slice(s.depth).replace(/^ /, '') : line);
    if (sections[n+1] && /^(?:>+ )?---$/.test(content.at(-2)) && content.at(-1)==='')
      content.splice(-2);
    const url = content[0]?.match(/^- URL: (https?:\/\/\S+)$/)?.[1];
    if (url) content.shift();
    const links = item('div','','links');
    links.append(link('定位','#'+post.id),'  ·  ',link('查看原帖 ↗',url || 'https://x.com/i/status/'+s.id));
    post.append(label,prose(content.join('\n').trim()),links);
    while (stack.length && stack.at(-1).depth >= s.depth) stack.pop();
    if (s.depth) post.classList.add('nested');
    (stack.at(-1)?.post || feed).append(post);
    stack.push({depth:s.depth,post});
  }
  for (const button of document.querySelectorAll('[data-mode]')) {
    button.onclick = () => {
      const mode = button.dataset.mode;
      for (const b of document.querySelectorAll('[data-mode]')) b.setAttribute('aria-pressed',b===button);
      for (const post of feed.querySelectorAll('.post'))
        post.open = mode==='full' || (mode==='main' && !post.classList.contains('nested'));
    };
  }
  function jump() {
    const target = document.getElementById(location.hash.slice(1));
    if (!target?.classList.contains('post')) return;
    for (let post=target; post!==feed; post=post.parentElement) post.open = true;
    target.scrollIntoView();
  }
  window.addEventListener('hashchange',jump);
  jump();
}

async function show({key,path,title,digest}) {
  const url = 'threads/'+key+'.md';
  const bytes = await (await read(url)).arrayBuffer();
  const hash = new Uint8Array(await crypto.subtle.digest('SHA-256',bytes));
  if (Array.from(hash,b=>b.toString(16).padStart(2,'0')).join('')!==digest)
    throw Error('全文与索引不匹配，请刷新后重试。');
  const text = new TextDecoder('utf-8',{fatal:true,ignoreBOM:true}).decode(bytes);
  document.title = title+' · Epistemic Radar';
  $('#title').textContent = title;
  $('#kicker').textContent = '讨论归档　/　'+key.slice(0,10);
  $('#status').textContent = bytes.byteLength.toLocaleString()+' 字节 · Markdown';
  $('#actions').hidden = false;
  $('#markdown').href = url;
  $('#archive').href = project+'/blob/main/'+path.split('/').map(encodeURIComponent).join('/');
  const src = text.match(/^Source: (https?:\/\/(?:(?:www|mobile|m)\.)?(?:x|twitter)\.com\/\S+)$/m);
  if (src) {
    $('#source').href = src[1];
    $('#source').hidden = false;
  }
  $('#copy').onclick = async () => {
    try {
      await navigator.clipboard.writeText(text);
      $('#copy').textContent = '已复制全文';
      setTimeout(()=>$('#copy').textContent='复制全文',2000);
    } catch { $('#copy').textContent = '请打开 Markdown 复制'; }
  };
  posts(text);
}

async function start() {
  const params = new URLSearchParams(location.search);
  const key = params.get('key');
  const tsv = params.get('tsv') || (key ? 'captures/lookup-'+key.slice(0,2)+'.tsv' : 'catalog.tsv');
  if ((tsv!=='catalog.tsv' && !/^captures\/lookup-[0-9a-f]{2}\.tsv$/.test(tsv)) ||
      (key!==null && !validKey.test(key))) throw Error('请使用 Radar 的查询表路径和完整存档编号。');
  const rows = entries(await (await read(tsv)).text());
  if (key===null) return directory(rows);
  const row = rows.find(r=>r.key===key);
  if (!row) throw Error('这份查询表中没有该讨论。请检查编号或刷新索引。');
  await show(row);
}
start().catch(error=>{
  $('#title').textContent='暂时无法打开讨论';
  $('#status').setAttribute('role','alert');
  $('#status').textContent=error.message;
  feed.replaceChildren(link('查看讨论目录','./'));
});
