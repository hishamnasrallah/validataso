"""Site customizations for test environment.

This module automatically aliases old package names to `reflex.surveychat_app`
so that tests referencing the old `surveychat_app` location continue to work.
"""
import sys
import os
print(f"--- Executing sitecustomize.py from {os.path.abspath(__file__)} ---", file=sys.stderr)

import importlib
import types

os.environ.setdefault("TESTING", "true")

_actual_pkg_name = 'reflex.surveychat_app'
_old_aliases = ['surveychat_app', 'reflex.surveychat_app']

try:
    _actual_pkg = importlib.import_module(_actual_pkg_name)
    print(f"--- Successfully imported actual package: {_actual_pkg_name} ---", file=sys.stderr)

    for alias in _old_aliases:
        if alias not in sys.modules:
            # Create a new module object for the alias
            alias_module = types.ModuleType(alias)
            
            # Copy the contents and path from the actual package
            alias_module.__dict__.update(_actual_pkg.__dict__)
            if hasattr(_actual_pkg, '__path__'):
                alias_module.__path__ = _actual_pkg.__path__
            
            sys.modules[alias] = alias_module
            print(f"--- Created alias '{alias}' for '{_actual_pkg_name}' ---", file=sys.stderr)

    # Now, handle submodules that might be imported directly.
    # This ensures that `from surveychat_app.state import AppState` works
    # by making sure `surveychat_app.state` is also an alias.
    for mod_name, mod in list(sys.modules.items()):
        if mod_name.startswith(_actual_pkg_name + '.'):
            for alias_base in _old_aliases:
                aliased_submodule_name = mod_name.replace(_actual_pkg_name, alias_base, 1)
                if aliased_submodule_name not in sys.modules:
                    sys.modules[aliased_submodule_name] = mod
                    print(f"--- Aliased submodule: {aliased_submodule_name} -> {mod_name} ---", file=sys.stderr)

except (ImportError, AttributeError) as e:
    print(f"--- sitecustomize.py error: {e} ---", file=sys.stderr)
    pass 