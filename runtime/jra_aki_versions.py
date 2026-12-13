"""Select the AKI implementation that the Current Authority fingerprints (R50-R55 original, R56 provider-bound).

Each Authority keeps verifying exactly the bytes it pinned; nothing is relaxed. The R56 activation names its
runtime file; older activations have no runtime_path and resolve to the original modules.
"""
R56_RUNTIME = "runtime/jra_aki_v21_r56.py"


def _activation(authority):
    return ((authority or {}).get("family_scoped_authority", {}).get("JRA", {}).get("aki_v21_activation") or {})


def is_r56(authority):
    return _activation(authority).get("runtime_path") == R56_RUNTIME


def dispatch_module(authority):
    if is_r56(authority):
        import jra_aki_dispatch_r56 as m
    else:
        import jra_aki_dispatch as m
    return m


def apply_authorized_v21(request, source, authority, *, root):
    return dispatch_module(authority).apply_authorized_v21(request, source, authority, root=root)


def compile_features(request, source, policy, *, authority):
    if is_r56(authority):
        from jra_aki_v21_features_r56 import compile_features as f
    else:
        from jra_aki_v21_features import compile_features as f
    return f(request, source, policy)
