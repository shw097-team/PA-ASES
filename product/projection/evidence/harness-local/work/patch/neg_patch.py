
from pa_ases.poc0.store import Store
_orig = Store.get_document
def _broken(self, doc_id, **kw):
    d = _orig(self, doc_id, **kw)
    d["content"] = d["content"][:1]
    return d
Store.get_document = _broken
