"""Shared builder for the 01·02·03 step demos on product pages (same markup as the home page)."""

RING = ('<span class="ring" aria-hidden="true"><svg viewBox="0 0 52 52"><circle class="track" cx="26" cy="26" r="23"/>'
        '<circle class="fill" cx="26" cy="26" r="23"/></svg>{n}</span>')


def demo(section_id, eyebrow, title, label, steps, kind='phones', lede=''):
    """steps: list of (title, description, art placeholder name, scale class)."""
    tabs, panels = [], []
    for i, (t, d, art, scale) in enumerate(steps, 1):
        sel = 'true' if i == 1 else 'false'
        ti = '' if i == 1 else ' tabindex="-1"'
        tabs.append(f'''            <button class="demo-tab" type="button" role="tab" id="st-{i}" aria-controls="sp-{i}" aria-selected="{sel}"{ti}>
              {RING.format(n=f"0{i}")}
              <span><b>{t}</b><span class="d">{d}</span></span>
            </button>''')
        wrap = (f'<div class="phw {scale}" aria-hidden="true">{{{{ART_{art}}}}}</div>' if kind == 'phones'
                else f'<div class="dkw demo" aria-hidden="true">{{{{ART_{art}}}}}</div>')
        hid = '' if i == 1 else ' hidden'
        panels.append(f'''            <div class="demo-panel" id="sp-{i}" role="tabpanel" aria-labelledby="st-{i}"{hid}>
              {wrap}
            </div>''')
    lede_html = f'\n          <p class="lede">{lede}</p>' if lede else ''
    return f'''    <section class="section" id="{section_id}" style="padding-top:0;" aria-labelledby="{section_id}-title">
      <div class="wrap">
        <div class="head center reveal">
          <p class="eyebrow">{eyebrow}</p>
          <h2 id="{section_id}-title">{title}</h2>{lede_html}
        </div>
        <div class="demo demo-wrap reveal">
          <div class="demo-tabs" role="tablist" aria-label="{label}" aria-orientation="vertical">
{chr(10).join(tabs)}
          </div>
          <div class="demo-stage {kind}">
{chr(10).join(panels)}
          </div>
        </div>
      </div>
    </section>

'''
