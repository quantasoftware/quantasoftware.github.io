// Trace the prototype's phone screen into static, absolutely positioned HTML.
// Returns the inner HTML for a 390 x 844 stage.
(() => {
  const ph = document.querySelector('main.phone');
  const R = ph.getBoundingClientRect();
  const r1 = v => Math.round(v * 2) / 2;
  const TRANSPARENT = c => !c || c === 'rgba(0, 0, 0, 0)' || /\/ 0\)$/.test(c) || c === 'transparent';
  const esc = t => t.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

  function visible(e) {
    const s = getComputedStyle(e);
    if (s.display === 'none' || s.visibility === 'hidden') return false;
    if (+s.opacity < 0.01) return false;
    return true;
  }
  function inView(r) {
    return !(r.bottom < R.top - 2 || r.top > R.bottom + 2 || r.right < R.left - 2 || r.left > R.right + 2);
  }
  function boxStyle(s, pseudo) {
    const o = [];
    if (!TRANSPARENT(s.backgroundColor)) o.push('background-color:' + s.backgroundColor);
    if (s.backgroundImage !== 'none') {
      o.push('background-image:' + s.backgroundImage);
      if (s.backgroundSize !== 'auto') o.push('background-size:' + s.backgroundSize);
      if (s.backgroundPosition !== '0% 0%') o.push('background-position:' + s.backgroundPosition);
      if (s.backgroundRepeat !== 'repeat') o.push('background-repeat:' + s.backgroundRepeat);
    }
    const sides = ['Top', 'Right', 'Bottom', 'Left'];
    const bw = sides.map(x => s['border' + x + 'Width']);
    const bc = sides.map(x => s['border' + x + 'Color']);
    const bs = sides.map(x => s['border' + x + 'Style']);
    if (bw.some((w, i) => w !== '0px' && bs[i] !== 'none')) {
      if (new Set(bw).size === 1 && new Set(bc).size === 1 && new Set(bs).size === 1) o.push(`border:${bw[0]} ${bs[0]} ${bc[0]}`);
      else sides.forEach((x, i) => { if (bw[i] !== '0px' && bs[i] !== 'none') o.push(`border-${x.toLowerCase()}:${bw[i]} ${bs[i]} ${bc[i]}`); });
    }
    if (s.borderRadius !== '0px') o.push('border-radius:' + s.borderRadius);
    if (s.boxShadow !== 'none') o.push('box-shadow:' + s.boxShadow);
    if (s.backdropFilter && s.backdropFilter !== 'none') o.push('backdrop-filter:' + s.backdropFilter, '-webkit-backdrop-filter:' + s.backdropFilter);
    if (s.filter !== 'none') o.push('filter:' + s.filter);
    if (+s.opacity < 1) o.push('opacity:' + (+s.opacity).toFixed(3).replace(/0+$/, ''));
    const mask = [s.maskImage, s.webkitMaskImage].find(m => m && m !== 'none');
    if (mask) {
      o.push('-webkit-mask-image:' + mask, 'mask-image:' + mask);
      const ms = s.maskSize || s.webkitMaskSize, mp = s.maskPosition || s.webkitMaskPosition, mr = s.maskRepeat || s.webkitMaskRepeat;
      if (ms && ms !== 'auto') o.push('-webkit-mask-size:' + ms, 'mask-size:' + ms);
      if (mp && mp !== '0% 0%') o.push('-webkit-mask-position:' + mp, 'mask-position:' + mp);
      if (mr && mr !== 'repeat') o.push('-webkit-mask-repeat:' + mr, 'mask-repeat:' + mr);
    }
    if (s.mixBlendMode !== 'normal') o.push('mix-blend-mode:' + s.mixBlendMode);
    if ((s.overflow !== 'visible' && s.overflow !== '') || s.overflowX === 'hidden' || s.overflowX === 'clip') o.push('overflow:hidden');
    if (s.outlineStyle !== 'none' && s.outlineWidth !== '0px') o.push(`outline:${s.outlineWidth} ${s.outlineStyle} ${s.outlineColor}`, 'outline-offset:' + s.outlineOffset);
    return o;
  }
  function hasBox(s) {
    return boxStyle(s).length > 0;
  }
  const INLINE = new Set(['inline', 'inline-block', 'contents']);
  function inlineOnly(e) {
    // a text container: direct text, and every element child is plain inline text (or an svg/img)
    let text = false;
    for (const n of e.childNodes) {
      if (n.nodeType === 3 && n.textContent.trim()) text = true;
      if (n.nodeType === 1) {
        const cs = getComputedStyle(n);
        if (!visible(n)) continue;
        if (n.tagName.toLowerCase() === 'svg' || n.tagName === 'IMG') continue;
        if (n.tagName === 'BR') continue;
        if (!INLINE.has(cs.display) || cs.position === 'absolute' || cs.position === 'fixed') return false;
        if (!inlineOnly2(n)) return false;
      }
    }
    return text;
  }
  function inlineOnly2(e) {
    for (const n of e.children) {
      const cs = getComputedStyle(n);
      if (!visible(n)) continue;
      if (n.tagName.toLowerCase() === 'svg' || n.tagName === 'IMG' || n.tagName === 'BR') continue;
      if (!INLINE.has(cs.display) || cs.position === 'absolute') return false;
      if (!inlineOnly2(n)) return false;
    }
    return true;
  }
  function textStyle(s, base) {
    const o = [];
    const fam = s.fontFamily;
    if (!/Geist/.test(fam.split(',')[0])) o.push('font-family:' + fam.replace(/"/g, "'"));
    o.push(`font:${s.fontStyle === 'italic' ? 'italic ' : ''}${s.fontWeight} ${s.fontSize}/${s.lineHeight} ${/Geist/.test(fam.split(',')[0]) ? 'Geist,sans-serif' : fam.replace(/"/g, "'")}`);
    o.splice(0, o.length - 1);
    o.push('color:' + s.color);
    if (s.letterSpacing !== 'normal' && s.letterSpacing !== '0px') o.push('letter-spacing:' + s.letterSpacing);
    if (s.textAlign !== 'start' && s.textAlign !== 'left') o.push('text-align:' + s.textAlign);
    if (s.textTransform !== 'none') o.push('text-transform:' + s.textTransform);
    if (s.textDecorationLine !== 'none') o.push(`text-decoration:${s.textDecorationLine} ${s.textDecorationColor}`);
    if (s.whiteSpace !== 'normal') o.push('white-space:' + s.whiteSpace);
    if (s.textOverflow === 'ellipsis') o.push('text-overflow:ellipsis', 'overflow:hidden');
    if (s.webkitLineClamp && s.webkitLineClamp !== 'none') o.push('display:-webkit-box', '-webkit-box-orient:vertical', '-webkit-line-clamp:' + s.webkitLineClamp, 'overflow:hidden');
    if (s.fontVariantNumeric !== 'normal') o.push('font-variant-numeric:' + s.fontVariantNumeric);
    if (s.textWrap && s.textWrap !== 'wrap') o.push('text-wrap:' + s.textWrap);
    return o;
  }
  function svgOut(e, x, y, w, h) {
    const c = e.cloneNode(true);
    const src = [e, ...e.querySelectorAll('*')];
    const dst = [c, ...c.querySelectorAll('*')];
    src.forEach((n, i) => {
      const cs = getComputedStyle(n);
      const d = dst[i];
      d.removeAttribute('class');
      const st = [];
      if (n === e) st.push('color:' + cs.color);
      if (cs.fill) st.push('fill:' + cs.fill);
      if (cs.stroke && cs.stroke !== 'none') st.push('stroke:' + cs.stroke, 'stroke-width:' + cs.strokeWidth, 'stroke-linecap:' + cs.strokeLinecap, 'stroke-linejoin:' + cs.strokeLinejoin);
      if (+cs.opacity < 1) st.push('opacity:' + cs.opacity);
      if (cs.fillOpacity !== '1') st.push('fill-opacity:' + cs.fillOpacity);
      if (cs.strokeDasharray && cs.strokeDasharray !== 'none') st.push('stroke-dasharray:' + cs.strokeDasharray);
      if (n !== e && cs.transform && cs.transform !== 'none' && !n.getAttribute('transform')) st.push('transform:' + cs.transform, 'transform-origin:' + cs.transformOrigin, 'transform-box:' + cs.transformBox);
      d.setAttribute('style', st.join(';'));
    });
    c.querySelectorAll('use').forEach(u => {
      const id = u.getAttribute('href') || u.getAttribute('xlink:href');
      const sym = id && document.querySelector(id);
      if (!sym) return;
      if (sym.getAttribute('viewBox') && !c.getAttribute('viewBox')) c.setAttribute('viewBox', sym.getAttribute('viewBox'));
      const g = document.createElementNS('http://www.w3.org/2000/svg', 'g');
      g.setAttribute('style', u.getAttribute('style') || '');
      // copy computed paint into the symbol's shapes
      const shapes = sym.cloneNode(true);
      [...shapes.querySelectorAll('*')].forEach((n, i) => {
        const orig = [...sym.querySelectorAll('*')][i]; const cs = getComputedStyle(orig);
        n.removeAttribute('class');
      });
      g.innerHTML = shapes.innerHTML;
      u.replaceWith(g);
    });
    c.setAttribute('width', r1(w)); c.setAttribute('height', r1(h));
    c.removeAttribute('aria-hidden');
    const st = c.getAttribute('style');
    c.setAttribute('style', `left:${r1(x)}px;top:${r1(y)}px;` + st);
    let html = c.outerHTML.replace(/\s+/g, ' ').replace(/ xmlns="http:\/\/www.w3.org\/2000\/svg"/, '');
    return '<svg class="t"' + html.slice(4);
  }
  function inlineHTML(e, parentStyle) {
    let out = '';
    for (const n of e.childNodes) {
      if (n.nodeType === 3) { out += esc(n.textContent.replace(/\s+/g, ' ')); continue; }
      if (n.nodeType !== 1 || !visible(n)) continue;
      const tag = n.tagName.toLowerCase();
      if (tag === 'br') { out += '<br>'; continue; }
      if (tag === 'svg') {
        const r = n.getBoundingClientRect();
        const s = svgOut(n, 0, 0, r.width, r.height).replace(/^<svg class="t" /, '<svg ').replace(/style="left:[^;]*;top:[^;]*;/, 'style="vertical-align:middle;');
        out += s; continue;
      }
      if (tag === 'img') { out += `<img src="${n.currentSrc || n.src}" width="${r1(n.getBoundingClientRect().width)}" height="${r1(n.getBoundingClientRect().height)}" alt="" style="vertical-align:middle">`; continue; }
      const cs = getComputedStyle(n);
      const st = [];
      if (cs.fontWeight !== parentStyle.fontWeight) st.push('font-weight:' + cs.fontWeight);
      if (cs.color !== parentStyle.color) st.push('color:' + cs.color);
      if (cs.fontSize !== parentStyle.fontSize) st.push('font-size:' + cs.fontSize);
      if (cs.fontStyle !== parentStyle.fontStyle) st.push('font-style:' + cs.fontStyle);
      if (cs.textDecorationLine !== 'none' && cs.textDecorationLine !== parentStyle.textDecorationLine) st.push(`text-decoration:${cs.textDecorationLine} ${cs.textDecorationColor}`);
      if (cs.verticalAlign !== 'baseline') st.push('vertical-align:' + cs.verticalAlign);
      if (cs.fontFamily !== parentStyle.fontFamily) st.push('font-family:' + cs.fontFamily.replace(/"/g, "'"));
      boxStyle(cs).forEach(x => { if (!/^overflow/.test(x)) st.push(x); });
      if (cs.display === 'inline-block') st.push('display:inline-block');
      ['paddingLeft', 'paddingRight', 'paddingTop', 'paddingBottom', 'marginLeft', 'marginRight'].forEach(p => { if (cs[p] !== '0px') st.push(p.replace(/[A-Z]/, m => '-' + m.toLowerCase()) + ':' + cs[p]); });
      out += `<span${st.length ? ' style="' + st.join(';') + '"' : ''}>${inlineHTML(n, cs)}</span>`;
    }
    return out;
  }
  function pseudo(e, which, w, h) {
    const s = getComputedStyle(e, which);
    if (!s || s.content === 'none' || s.content === 'normal' || s.display === 'none') return '';
    const st = boxStyle(s);
    if (!st.length && s.content === '""') return '';
    if (s.position !== 'absolute') {
      if (s.content !== '""' && s.content !== 'none') return '';   // text pseudo inline: skip
      return '';
    }
    const pos = [];
    ['top', 'left', 'right', 'bottom', 'width', 'height'].forEach(k => { if (s[k] !== 'auto') pos.push(k + ':' + s[k]); });
    if (s.transform !== 'none') pos.push('transform:' + s.transform);
    let txt = '';
    if (s.content && s.content !== '""') txt = esc(s.content.replace(/^"|"$/g, ''));
    return `<x-b style="${pos.concat(st).join(';')}">${txt}</x-b>`;
  }

  // position of e relative to an emitted ancestor box (anc rect = untransformed origin)
  function walk(e, ox, oy, depth, inTransform) {
    if (!visible(e)) return '';
    const tag = e.tagName.toLowerCase();
    const s = getComputedStyle(e);
    let r = e.getBoundingClientRect();
    if (!inView(r) && s.overflow === 'visible') {
      // its children may still be in view; keep going
    }
    let x, y, w, h;
    const hasT = s.transform !== 'none' && tag !== 'svg' && !/^matrix\(1, 0, 0, 1, /.test(s.transform);
    if (hasT || inTransform) {
      // untransformed size; centre from the transformed rect
      w = e.offsetWidth || r.width; h = e.offsetHeight || r.height;
      if (inTransform) {
        // offset within the transformed ancestor: walk offsetParents
        let p = e, dx = 0, dy = 0;
        while (p && p !== inTransform.el) { dx += p.offsetLeft; dy += p.offsetTop; p = p.offsetParent; }
        x = dx - inTransform.ox; y = dy - inTransform.oy;
      } else {
        const m = new DOMMatrix(s.transform === 'none' ? undefined : s.transform);
        x = r.left + r.width / 2 - w / 2 - R.left - ox - m.e; y = r.top + r.height / 2 - h / 2 - R.top - oy - m.f;
      }
    } else {
      x = r.left - R.left - ox; y = r.top - R.top - oy; w = r.width; h = r.height;
    }
    if (tag === 'svg') {
      if (r.width < 1) return '';
      if (inTransform && isNaN(x)) { x = 0; y = 0; }
      return svgOut(e, x, y, r.width, r.height);
    }
    if (tag === 'img') {
      if (r.width < 1) return '';
      const st = boxStyle(s);
      if (s.objectFit !== 'fill') st.push('object-fit:' + s.objectFit);
      return `<img class="t" src="${e.currentSrc || e.src}" alt="" style="left:${r1(x)}px;top:${r1(y)}px;width:${r1(w)}px;height:${r1(h)}px;${st.join(';').replace(/"/g, '&quot;')}">`;
    }
    if (r.width < 0.5 && r.height < 0.5 && s.overflow === 'visible') {
      let out = ''; for (const c of e.children) out += walk(c, ox, oy, depth, inTransform); return out;
    }
    const isText = inlineOnly(e);
    const box = boxStyle(s);
    const before = pseudo(e, '::before', w, h), after = pseudo(e, '::after', w, h);
    const looseText = [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
    const emit = isText || looseText || box.length || hasT || before || after || (s.zIndex !== 'auto' && s.position !== 'static');
    if (!emit) {
      let out = ''; for (const c of e.children) out += walk(c, ox, oy, depth, inTransform); return out;
    }
    const wTxt = isText ? Math.ceil(w * 2) / 2 + (s.whiteSpace !== 'normal' || s.textOverflow === 'ellipsis' || h < (parseFloat(s.lineHeight) || parseFloat(s.fontSize) * 1.25) * 1.5 ? 1 : 0) : r1(w);
    const st = [`left:${r1(x)}px`, `top:${r1(y)}px`, `width:${wTxt}px`, `height:${r1(h)}px`].concat(box);
    if (hasT) st.push('transform:' + s.transform, 'transform-origin:' + s.transformOrigin);
    if (s.zIndex !== 'auto' && s.position !== 'static') st.push('z-index:' + s.zIndex);
    let inner = before;
    if (isText) {
      textStyle(s).forEach(t => st.push(t));
      const lh = parseFloat(s.lineHeight) || parseFloat(s.fontSize) * 1.25;
      if (s.whiteSpace === 'normal' && e.getClientRects().length && (r.height - parseFloat(s.paddingTop) - parseFloat(s.paddingBottom)) < lh * 1.5) st.push('white-space:nowrap');
      ['paddingTop', 'paddingRight', 'paddingBottom', 'paddingLeft'].forEach(p => { if (s[p] !== '0px') st.push(p.replace(/[A-Z]/, m => '-' + m.toLowerCase()) + ':' + s[p]); });
      if (tag === 'button' && !/flex|grid/.test(s.display)) {
        st.push('display:flex', 'align-items:center', 'justify-content:' + (s.textAlign === 'center' ? 'center' : /right|end/.test(s.textAlign) ? 'flex-end' : 'flex-start'));
      }
      if (/flex|grid/.test(s.display)) {
        st.push('display:' + (s.display.includes('grid') ? 'grid' : 'flex'));
        if (s.alignItems !== 'normal') st.push('align-items:' + s.alignItems);
        if (s.justifyContent !== 'normal') st.push('justify-content:' + s.justifyContent);
        if (s.flexDirection !== 'row' && s.display.includes('flex')) st.push('flex-direction:' + s.flexDirection);
        if (s.gap !== 'normal' && s.gap !== '0px') st.push('gap:' + s.gap);
        if (s.placeItems && s.display.includes('grid') && s.placeItems !== 'normal') st.push('place-items:' + s.placeItems);
      }
      // text inside: keep inline children
      inner += inlineHTML(e, s);
      // non-inline (positioned) children of a text container are none by definition
    } else {
      // children: borders shift the content box; positions are relative to the border box via absolute (padding box)
      const bl = parseFloat(s.borderLeftWidth) || 0, bt = parseFloat(s.borderTopWidth) || 0;
      let tctx = inTransform;
      if (hasT) tctx = { el: e, ox: 0, oy: 0 };
      else if (inTransform) tctx = { el: inTransform.el, ox: inTransform.ox + x + bl, oy: inTransform.oy + y + bt };
      const kids = [...e.children];
      let start = 0;
      kids.forEach((k, i) => {
        if (!visible(k)) return;
        const ks = getComputedStyle(k), kr = k.getBoundingClientRect();
        const opaque = /^rgb\(/.test(ks.backgroundColor) && +ks.opacity === 1 && ks.transform === 'none';
        if (opaque && kr.left <= r.left + 1 && kr.top <= r.top + 1 && kr.right >= r.right - 1 && kr.bottom >= r.bottom - 1 && i > start) start = i;
      });
      // loose text directly inside a layout container (e.g. a flex chip's number)
      if (!tctx) for (const n of e.childNodes) {
        if (n.nodeType !== 3 || !n.textContent.trim()) continue;
        const rg = document.createRange(); rg.selectNodeContents(n); const tr = rg.getBoundingClientRect();
        if (tr.width < 1) continue;
        const ts = textStyle(s).filter(t => !/overflow|ellipsis/.test(t));
        inner += `<x-b style="left:${r1(tr.left - r.left - bl)}px;top:${r1(tr.top - r.top - bt)}px;width:${r1(tr.width + 1)}px;height:${r1(tr.height)}px;${ts.join(';')};${rg.getClientRects().length > 1 ? 'text-align:' + (s.textAlign === 'start' ? 'left' : s.textAlign) : 'white-space:nowrap'}">${esc(n.textContent.trim())}</x-b>`;
      }
      for (const c of kids.slice(start)) {
        if (tctx) inner += walk(c, 0, 0, depth + 1, tctx);
        else inner += walk(c, r.left - R.left + bl, r.top - R.top + bt, depth + 1, null);
      }
    }
    inner += after;
    return `<x-b style="${st.join(';').replace(/"/g, '&quot;')}">${inner}</x-b>`;
  }
  const s0 = getComputedStyle(ph);
  let out = '';
  for (const c of ph.children) out += walk(c, 0, 0, 0, null);
  return { bg: s0.backgroundColor, html: out };
})()
