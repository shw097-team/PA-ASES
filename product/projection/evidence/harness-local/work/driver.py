
import json, sys
from pa_ases.poc0.store import Store
db, op = sys.argv[1], sys.argv[2]
st = Store(db)
if op == "create":
    print(json.dumps(st.create_document(content=open(sys.argv[3], "rb").read(),
                                        file_name="note.txt", title="臺北")))
elif op == "read":
    d = st.get_document(int(sys.argv[3]))
    print(json.dumps({"content": d["content"], "file_name": d["file_name"]}))
