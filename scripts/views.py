from html import escape
import json
from pathlib import Path
import subprocess
from search_metadata import add_search_metadata

def render_views(stage, template, tool):
    examples = json.loads((stage/'examples.json').read_text())
    # Share arithmetic with the interactive form when generating each indexable result.
    rendered = subprocess.check_output(['node', str(Path(__file__).parent/'render.mjs'), str(stage)], text=True)
    cards = json.loads(rendered)
    for slug, example in [('',examples[0]), *[(e['slug'],e) for e in examples]]:
        base = '../' if slug else './'
        folder = stage/slug
        folder.mkdir(exist_ok=True)
        page = template.replace('ASSET_BASE',base)
        title = example['title'] if slug else tool['title']
        desc = example['description'] if slug else tool['description']
        view = dict(tool, title=title, description=desc, url=tool['url']+(slug+'/' if slug else ''))
        if slug:
            page=page.replace(escape(tool['title']),escape(title)).replace(escape(tool['description']),escape(desc))
        summary=cards[example['slug']]
        links=''.join(f'<a href="{base}{e["slug"]}/">{escape(e["title"])}</a>' for e in examples)
        for token, val in {'EXAMPLE_SLUG':example['slug'],'RESULT_HEAD':summary['headline'],'RESULT_COSTS':summary['totals'],'RESULT_BREAK':summary['crossover']}.items():
            page=page.replace(token,escape(val))
        page=page.replace('EXAMPLE_LINKS',links)
        (folder/'index.html').write_text(add_search_metadata(page,view,category='FinanceApplication'))

def phone_view(stage, tool, reporting, on_coolcode):
    """Publish the device decision separately with the same model used for editing."""
    view = dict(tool, title='Buy a phone outright or finance it in Canada?',
                description='Compare a phone offer with your current plan. Check the store card, buyout, return value and the cost of losing your old rate.',
                url=tool['url']+'phone-deal/')
    values = json.loads(subprocess.check_output(
        ['node', str(Path(__file__).parent/'phone-render.mjs')], text=True))
    html = (stage/'phone-deal/index.html').read_text()
    for token, value in reporting.items():
        html = html.replace(token, value if on_coolcode else '')
    for key, label, value in values['phoneFields']:
        is_use = key == 'use'
        is_term = key == 'months'
        kind = 'range' if is_use else 'number'
        step = 1 if is_use or is_term else '0.01'
        low, high = (1, 120) if is_term else (0, 100 if is_use else 100000)
        mode = 'numeric' if is_term or is_use else 'decimal'
        prefix = '' if is_use or is_term else '<i aria-hidden="true">$</i>'
        field = (f'<label for="{key}">{escape(label)}</label><div class="input">{prefix}'
                 f'<input id="{key}" name="{key}" type="{kind}" inputmode="{mode}" value="{value}"'
                 f' min="{low}" max="{high}" step="{step}"'+ ('>' if is_use else ' required>')+'</div>')
        html = html.replace('<!-- field '+key+' -->',field)
    for k,v in [('TITLE',view['title']),('DESCRIPTION',view['description']),
                ('TOOL_ID',tool['id']),('SOURCE_URL',tool['source']),('EXAMPLE',values['example'])]:
        html = html.replace('{{'+k+'}}',escape(v))
    if '{{' in html or '<!-- field' in html:
        raise ValueError('Incomplete phone deal page')
    (stage/'phone-deal/index.html').write_text(add_search_metadata(html,view,category='FinanceApplication'))
