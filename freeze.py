import os
from flask_frozen import Freezer
from app import app

app.config['FREEZER_DESTINATION'] = 'docs'
app.config['FREEZER_RELATIVE_URLS'] = True
app.config['FREEZER_REMOVE_EXTRA_FILES'] = False

freezer = Freezer(app)

BASE = '/explorit'

def fix_static_paths():
    for root, _, files in os.walk('docs'):
        for name in files:
            if name.endswith(('.html', '.css', '.js')):
                path = os.path.join(root, name)
                with open(path, encoding='utf-8') as f:
                    text = f.read()
                text = (text.replace('"/static/', f'"{BASE}/static/')
                            .replace("'/static/", f"'{BASE}/static/")
                            .replace('(/static/', f'({BASE}/static/'))
                with open(path, 'w', encoding='utf-8') as f:
                    f.write(text)

if __name__ == '__main__':
    freezer.freeze()
    fix_static_paths()
    print("Done! Check the docs folder.")