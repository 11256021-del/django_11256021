import os
import sys
import django
import traceback
from pathlib import Path

# Ensure project root is on sys.path so the project package can be imported
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_11256021.settings')

django.setup()

from django.test import Client
from django.urls import get_resolver, URLPattern, URLResolver

c = Client()


def iter_patterns(patterns, prefix=''):
    """Recursively yield static URL paths (skip parameterized patterns)."""
    for p in patterns:
        if isinstance(p, URLPattern):
            route = prefix + str(p.pattern)
            # skip parameterized/regex patterns that contain '<' or '('
            if ('<' in route) or ('(' in route) or ('^' in route):
                continue
            yield route
        elif isinstance(p, URLResolver):
            new_prefix = prefix + str(p.pattern)
            yield from iter_patterns(p.url_patterns, prefix=new_prefix)


print('Starting URL checks (auto-discovered)...')
root_resolver = get_resolver()
paths = set()
for path in iter_patterns(root_resolver.url_patterns):
    # normalize path to start with '/'
    p = path if path.startswith('/') else '/' + path
    # remove trailing '$' if present (regex remnants)
    p = p.rstrip('$')
    paths.add(p)

# Add some common admin/test paths
paths.update(['/', '/admin/'])

for u in sorted(paths):
    print('\n-->', u)
    try:
        # follow redirects to get the final status
        r = c.get(u, follow=True)
        print('Status:', r.status_code)
        if getattr(r, 'redirect_chain', None):
            print('Redirect chain:', r.redirect_chain)
        if r.status_code >= 400:
            body = r.content.decode('utf-8', errors='replace')
            print('Body (truncated):')
            print(body[:800])
    except Exception:
        print('EXCEPTION for', u)
        traceback.print_exc()

print('\nURL checks complete.')

