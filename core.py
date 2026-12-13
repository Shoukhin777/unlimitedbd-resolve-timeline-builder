# Created and owned by Shoukhin.
import json,re,math
from pathlib import Path
def ident(x):
    if not isinstance(x,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}",x):raise ValueError("invalid identifier")
    return x
def integer(x,lo=0,hi=10**9):
    if type(x) is not int or not lo<=x<=hi:raise ValueError("integer outside bounds")
    return x
def text(x,n=200):
    if not isinstance(x,str) or not x.strip() or len(x)>n or any(ord(c)<32 for c in x):raise ValueError("invalid text")
    return x
def rows(x,n=256):
    if not isinstance(x,list) or len(x)>n:raise ValueError("invalid array")
    return x
def resolve_app():
    import DaVinciResolveScript as sdk
    app=sdk.scriptapp("Resolve")
    if not app:raise RuntimeError("Resolve scripting unavailable")
    return app
def current_project(app):
    pm=app.GetProjectManager()
    p=pm.GetCurrentProject() if pm else None
    if not p:raise RuntimeError("no project")
    return p
def run(d):
    p=text(d["project"],100);t=text(d["timeline"],100);fps=integer(d["fps"],12,120);out=[];cursor=0
    for x in rows(d["clips"],128):
        i=ident(x["media_id"]);a=integer(x["start"],0,1000000);b=integer(x["end"],a,min(a+12000,1000000));n=b-a+1
        out.append({"media_id":i,"start":a,"end":b,"record_offset":cursor,"frames":n});cursor+=n
    if not out or cursor>120000:raise ValueError("duration limit")
    return {"project":p,"timeline":t,"fps":fps,"frames":cursor,"clips":out}
def apply(d,app,media):
    plan=run(d);p=current_project(app)
    if p.GetName()!=plan["project"]:raise ValueError("wrong scratch project")
    if any(p.GetTimelineByIndex(i).GetName()==plan["timeline"] for i in range(1,integer(p.GetTimelineCount(),0,1000)+1)):raise ValueError("timeline exists")
    if not isinstance(media,dict) or any(x["media_id"] not in media or not media[x["media_id"]] for x in plan["clips"]):raise ValueError("missing media binding")
    fps=p.GetSetting("timelineFrameRate")
    try:actual=float(fps)
    except (ValueError,TypeError):raise ValueError("timeline rate unavailable") from None
    if actual!=plan["fps"]:raise ValueError("project frame rate mismatch")
    pool=p.GetMediaPool();timeline=pool.CreateEmptyTimeline(plan["timeline"])
    if not timeline or not p.SetCurrentTimeline(timeline):raise RuntimeError("timeline creation uncertain")
    items=pool.AppendToTimeline([{"mediaPoolItem":media[x["media_id"]],"startFrame":x["start"],"endFrame":x["end"]} for x in plan["clips"]])
    if not items or len(items)!=len(plan["clips"]):raise RuntimeError("append incomplete; inspect scratch timeline")
    return {"created":True,"clips_appended":len(items),"planned_frames":plan["frames"]}
