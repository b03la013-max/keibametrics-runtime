from __future__ import annotations
import datetime, hashlib, http.cookiejar, html, re, urllib.parse, urllib.request
from typing import Any, Dict, List, Tuple

try:
    from . import jra_official_access_retry as _access_retry
except ImportError:
    import jra_official_access_retry as _access_retry
try:
    from .source_acquisition import _decode, _html_text, _OfficialGradeTableExtractor, sha_obj, snapshot_from_bytes, utcnow, validate_public_url
except ImportError:
    from source_acquisition import _decode, _html_text, _OfficialGradeTableExtractor, sha_obj, snapshot_from_bytes, utcnow, validate_public_url

PROFILE="KM-JRA-OFFICIAL-RACE-CARD-DETAIL-v1.0-20260926"
BASE="https://www.jra.go.jp"
USER_AGENT="KeibaMetrics-JRA-Official-Detail/1.0"

class _DetailTableExtractor(_OfficialGradeTableExtractor):
    def __init__(self):
        super().__init__()
        self.jockey_cells={}
        self._jockey_link=None
        self._row_jockeys={}
        self.horse_cells={}
        self._horse_link=None
        self._row_horses={}

    def handle_starttag(self,tag,attrs):
        super().handle_starttag(tag,attrs)
        if tag.lower()=="tr":
            self._row_jockeys={}
            self._row_horses={}
        # Preserve JRA's explicit frame label only in this detail parser.
        # Other images and the shared text-table parser remain unchanged.
        if tag.lower()=="img" and self._cell is not None:
            labels=[value for key,value in attrs if key=="alt"]
            label=labels[0] if len(labels)==1 else None
            match=re.fullmatch(r"枠([1-8])(?:白|黒|赤|青|黄|緑|橙|桃)?",label or "")
            if match:self._cell.append(match.group(1))
        if tag.lower()=="a" and self._cell is not None:
            attrs=dict(attrs);token=None
            href=urllib.parse.urlsplit(str(attrs.get('href') or ''))
            if (href.path=='/JRADB/accessU.html' and href.netloc in ('','www.jra.go.jp')
                    and href.scheme in ('','https')):
                values=urllib.parse.parse_qs(href.query).get('CNAME') or []
                if len(values)==1 and re.fullmatch(r'pw01dud[0-9]+/[0-9A-Fa-f]{2}',values[0]):
                    self._horse_link={'cell':len(self._row or []),'token':values[0],'parts':[]}
            if (href.path=='/JRADB/accessK.html' and href.netloc in ('','www.jra.go.jp')
                    and href.scheme in ('','https')):
                values=urllib.parse.parse_qs(href.query).get('CNAME') or []
                if len(values)==1:token=values[0]
            action=re.search(r'''doAction\(\s*['"](/JRADB/accessK\.html)['"]\s*,\s*['"]([^'"]+)['"]\s*\)''',
                             str(attrs.get('onclick') or ''))
            if token is None and action:token=urllib.parse.unquote(action.group(2))
            if token and re.fullmatch(r'pw04kmk[0-9]{6}/[0-9A-Fa-f]{2}',token):
                self._jockey_link={'cell':len(self._row or []),'token':token,'parts':[]}

    def handle_data(self,data):
        if self._horse_link is not None:self._horse_link['parts'].append(data)
        if self._jockey_link is not None:self._jockey_link['parts'].append(data)
        super().handle_data(data)

    def handle_endtag(self,tag):
        if tag.lower()=='a' and self._horse_link is not None:
            link=self._horse_link;label=re.sub(r'\s+','',''.join(link['parts']))
            self._row_horses.setdefault(link['cell'],[]).append((label,link['token']))
            self._horse_link=None
        if tag.lower()=='a' and self._jockey_link is not None:
            link=self._jockey_link;label=_norm(''.join(link['parts']))
            if label:self._row_jockeys.setdefault(link['cell'],[]).append((label,link['token']))
            self._jockey_link=None
        if tag.lower()=='tr' and self._row is not None:
            self.jockey_cells[id(self._row)]=self._row_jockeys
            self.horse_cells[id(self._row)]=self._row_horses
        super().handle_endtag(tag)

def _norm(v:Any)->str:
    return re.sub(r"\s+"," ",str(v or "")).strip()

def _date8(v:str)->str:
    return datetime.date.fromisoformat(str(v).replace("/","-")).strftime("%Y%m%d")

def _fetch(opener,url:str,*,data:bytes|None=None,referer:str|None=None,prediction_cutoff:str|None=None)->Tuple[str,bytes,Dict[str,str]]:
    validate_public_url(url)
    h={"User-Agent":USER_AGENT,"Accept":"text/html,application/xhtml+xml;q=0.9,*/*;q=0.1","Accept-Language":"ja,en;q=0.4"}
    if referer:h["Referer"]=referer
    req=urllib.request.Request(url,data=data,headers=h)
    # Owner 2026-12-07 decision 11: one delayed retry per run for an official 403 on the pre-race
    # SOURCE path (it passes prediction_cutoff). Callers without a cutoff (same-day results
    # collector, replays) keep the old stop-on-403 behaviour.
    opened=(_access_retry.call_with_403_retry(lambda:opener.open(req,timeout=30),url=url,
                                              prediction_cutoff=prediction_cutoff)
            if prediction_cutoff else opener.open(req,timeout=30))
    with opened as resp:
        final=str(resp.geturl()); validate_public_url(final)
        raw=resp.read(6000000)
        return final,raw,{str(k).lower():str(v) for k,v in resp.headers.items()}

def _post(opener,token:str,referer:str,prediction_cutoff:str|None=None)->Tuple[str,bytes,Dict[str,str]]:
    data=urllib.parse.urlencode({"cname":token}).encode()
    return _fetch(opener,BASE+"/JRADB/accessD.html",data=data,referer=referer,prediction_cutoff=prediction_cutoff)

def _calendar_url(race_date:str)->str:
    d=datetime.date.fromisoformat(str(race_date).replace("/","-"))
    return f"{BASE}/keiba/calendar{d.year}/{d.year}/{d.month}/{d.strftime('%m%d')}.html"

def _discover_and_fetch(race_date:str,meeting_key:str,race_no:int,prediction_cutoff:str|None=None)->Tuple[bytes,Dict[str,str],str,Dict[str,str]]:
    d=_date8(race_date)
    key=re.sub(r"\D","",str(meeting_key or ""))
    if not re.fullmatch(r"\d{10}",key): raise ValueError("JRA_MEETING_KEY_INVALID")
    jar=http.cookiejar.CookieJar()
    opener=urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))
    u0,r0,h0=_fetch(opener,_calendar_url(race_date),prediction_cutoff=prediction_cutoff)
    s0=_decode(r0,h0.get("content-type",""))
    m=re.search(r"doAction\('/JRADB/accessD\.html'\s*,\s*'([^']+)'\)",s0)
    if not m: raise ValueError("JRA_DETAIL_ENTRY_TOKEN_NOT_FOUND")
    entry=m.group(1)
    u1,r1,h1=_post(opener,entry,u0,prediction_cutoff)
    s1=_decode(r1,h1.get("content-type",""))
    m=re.search(r"(pw01drl00"+re.escape(key)+re.escape(d)+r"/[0-9A-Fa-f]{2})",s1)
    if not m: raise ValueError("JRA_DETAIL_DAY_TOKEN_NOT_FOUND")
    day=m.group(1)
    u2,r2,h2=_post(opener,day,u1,prediction_cutoff)
    s2=_decode(r2,h2.get("content-type",""))
    prefix="pw01dde01"+key+f"{int(race_no):02d}"+d
    m=re.search(r"("+re.escape(prefix)+r"/[0-9A-Fa-f]{2})",s2)
    if not m: raise ValueError("JRA_DETAIL_RACE_TOKEN_NOT_FOUND")
    race=m.group(1)
    u3,r3,h3=_post(opener,race,u2,prediction_cutoff)
    return r3,h3,u3,{"entry_token":entry,"day_token":day,"race_token":race}

def parse_detail_race_context(raw:bytes, content_type:str="")->Dict[str,Any]|None:
    """Printed current card conditions; calendar is only a scheduled program."""
    text=_html_text(_decode(raw,content_type))
    head=re.search(r"(\d{4})年(\d{1,2})月(\d{1,2})日[（(][^）)]*[）)]\s*(\d+)回(札幌|函館|福島|新潟|東京|中山|中京|京都|阪神|小倉)(\d+)日\s+(\d+)レース",text)
    tm=re.search(r"発走時刻[：:]\s*(\d{1,2})時(\d{2})分",text)
    course=re.search(r"コース[：:]\s*([\d,]+)\s*メートル\s*[（(]([^）)]+)[）)]",text)
    if not (head and tm and course): return None
    y,m,d,meeting,venue,day,rn=head.groups()
    date=datetime.date(int(y),int(m),int(d)).isoformat()
    distance=int(course.group(1).replace(",",""))
    description=course.group(2)
    surface="ダ" if "ダ" in description else "芝" if "芝" in description else "障" if "障" in description else None
    if surface is None: return None
    before=text[tm.end():course.start()]
    classes=[x for x in ("新馬","未勝利","1勝クラス","2勝クラス","3勝クラス","オープン","リステッド","GⅠ","GⅡ","GⅢ") if x in before]
    weather=re.search(r"天候\s+(\S+)",before)
    going=re.search(r"(?:芝|ダート|ダ)\s+(良|稍重|重|不良)",before)
    try:
        from .jra_source_manifest import JRA_VENUE_NAMES
    except ImportError:
        from jra_source_manifest import JRA_VENUE_NAMES
    start=f"{int(tm.group(1)):02d}:{tm.group(2)}"
    return {"profile":"KM-JRA-OBSERVED-DETAIL-RACE-CONTEXT-v1",
            "official":True,"production_fact_authority":True,
            "venue_id":next(k for k,v in JRA_VENUE_NAMES.items() if v==venue),"venue_name":venue,
            "race_date":date,"race_no":int(rn),"meeting_no":int(meeting),"meeting_day":int(day),
            "distance_m":distance,"surface":surface,"course_variant":"外" if "外" in description else "内" if "内" in description else None,
            "race_class":classes[-1] if classes else None,
            "weight_rule":next((x for x in ("ハンデ","定量","別定") if x in before),None),
            "weather":weather.group(1) if weather else None,"going":going.group(1) if going else None,
            "start_time":start,"scheduled_post_at":f"{date}T{start}:00+09:00",
            "raw_race_context":before.strip()+" コース： "+course.group(0)}

def _num(v:Any)->int|None:
    m=re.search(r"-?\d+",str(v or "").replace(",",""))
    return int(m.group(0)) if m else None

def _flt(v:Any)->float|None:
    m=re.search(r"-?\d+(?:\.\d+)?",str(v or "").replace(",",""))
    return float(m.group(0)) if m else None

def _parse_identity(cell:str)->Dict[str,Any]:
    s=_norm(cell)
    name=s.split(" ")[0] if s else ""
    odds=pop=None
    m=re.search(r"(.+?)\s+(\d+(?:\.\d+)?)\s*\(\s*(\d+)\s*番人気\s*\)",s)
    if m:
        name=m.group(1).strip(); odds=float(m.group(2)); pop=int(m.group(3))
    rec=None
    m2=re.search(r"\((\d+)\.(\d+)\.(\d+)\.(\d+)\)",s)
    if m2:
        rec={"wins":int(m2.group(1)),"seconds":int(m2.group(2)),"thirds":int(m2.group(3)),"others":int(m2.group(4))}
        rec["starts"]=sum(rec.values())
    prize=None
    m3=re.search(r"([\d,]+)\s*万円",s)
    if m3: prize=int(m3.group(1).replace(",",""))
    sire=dam=damsire=None
    # Names may contain spaces (foreign-bred: "Into Mischief"); match lazily
    # between the official labels instead of stopping at the first space.
    m4=re.search(r"父[:：]\s*(.+?)\s+母[:：]\s*(.+?)\s*\(母の父[:：]\s*([^)]+)\)",s)
    if m4: sire,dam,damsire=[x.strip() for x in m4.groups()]
    trainer=None; trainer_base=None
    before=s.split("父：",1)[0]
    ms=list(re.finditer(r"([一-龯々ぁ-んァ-ヶー・A-Za-z.]+(?:\s+[一-龯々ぁ-んァ-ヶー・A-Za-z.]+)?)\((美浦|栗東|本会外)\)",before))
    if ms:
        trainer=ms[-1].group(1).strip(); trainer_base=ms[-1].group(2)
    bw=bwd=None
    mb=list(re.finditer(r"(\d{3})\s*kg(?:\s*\(\s*([+-]?\d+)\s*\))?",s,re.I))
    if mb:
        bw=int(mb[-1].group(1))
        if mb[-1].group(2) is not None: bwd=int(mb[-1].group(2))
    return {"horse_name":name,"win_odds":odds,"popularity_rank":pop,"career_record":rec,"total_prize_10k_yen":prize,
            "trainer":trainer,"trainer_base":trainer_base,"sire":sire,"dam":dam,"damsire":damsire,
            "current_body_weight":bw,"current_body_weight_change":bwd,"raw":s}

def _parse_current_person(cell:str)->Dict[str,Any]:
    s=_norm(cell)
    sex=age=color=None; assigned=None; jockey=None
    m=re.search(r"(牡|牝|騸|せん)(\d+)\s*/\s*([^\s]+)",s)
    if m: sex=m.group(1); age=int(m.group(2)); color=m.group(3)
    m2=re.search(r"(\d{2}(?:\.\d+)?)\s*kg\s+(.+)$",s)
    if m2: assigned=float(m2.group(1)); jockey=m2.group(2).strip()
    return {"sex":sex,"age":age,"color":color,"assigned_weight":assigned,"jockey":jockey,"raw":s}

def decode_passing_positions(digits:str,field_size:Any)->List[int]|None:
    """Decode concatenated corner calls; None when ambiguous or invalid."""
    s=str(digits or "")
    try:
        n=int(field_size)
    except (TypeError,ValueError):
        return None
    if not s.isdigit() or n<1:
        return None
    best=[]
    def walk(i,acc):
        if len(acc)>4:
            return
        if i==len(s):
            if acc:
                best.append(list(acc))
            return
        for w in (1,2):
            part=s[i:i+w]
            if len(part)<w or part.startswith("0"):
                continue
            v=int(part)
            if 1<=v<=n:
                acc.append(v); walk(i+w,acc); acc.pop()
    walk(0,[])
    if not best:
        return None
    # JRA cards list at least two calls whenever more than one digit is shown.
    multi=[c for c in best if len(c)>=2]
    if multi:
        best=multi
    def cost(c):
        return sum(abs(a-b) for a,b in zip(c,c[1:]))
    low=min(cost(c) for c in best)
    winners=[c for c in best if cost(c)==low]
    if len({(c[0],c[-1]) for c in winners})!=1:
        return None
    return min(winners,key=len)

def _parse_recent(cell:str)->Dict[str,Any]|None:
    s=_norm(cell)
    if not s or "着" not in s:return None
    out={"raw":s}
    m=re.search(r"(\d{4})年(\d{1,2})月(\d{1,2})日",s)
    if m: out["date"]=f"{int(m.group(1)):04d}-{int(m.group(2)):02d}-{int(m.group(3)):02d}"
    m=re.search(r"\d{1,2}日\s+([^\s]+)",s)
    if m: out["venue"]=m.group(1)
    m=re.search(r"(\d+)\s*着",s); out["finish"]=int(m.group(1)) if m else None
    m=re.search(r"(\d+)\s*頭",s); out["field_size"]=int(m.group(1)) if m else None
    m=re.search(r"(\d+)\s*番人気",s); out["popularity_rank"]=int(m.group(1)) if m else None
    m=re.search(r"(\d{2}(?:\.\d+)?)\s*kg\s+(\d{3,4})\s*(芝ダ|芝|ダ|障)",s)
    if m:
        out["assigned_weight"]=float(m.group(1)); out["distance_m"]=int(m.group(2)); out["surface"]=m.group(3)
    mt=re.search(r"(?:芝ダ|芝|ダ|障)\s+(\d+:\d{2}\.\d|\d{2,3}\.\d)",s)
    if mt: out["time"]=mt.group(1)
    # Open/handicap races print the official rating between going and weight.
    mg=re.search(r"\s((?:良|稍重|重|不良)(?:/(?:良|稍重|重|不良))?)\s+(?:(\d{2,3})\s+)?(\d{3})\s*kg",s)
    if mg:
        out["going"]=mg.group(1); out["body_weight"]=int(mg.group(3))
        if mg.group(2): out["rating"]=int(mg.group(2))
    mf=re.search(r"3F\s*(\d{2}\.\d)",s)
    if mf: out["final3f"]=float(mf.group(1))
    mm=re.search(r"\(([+-]?\d+(?:\.\d+)?)\)\s*$",s)
    if mm: out["margin"]=float(mm.group(1))
    pos=None
    if mg and mf:
        between=s[mg.end():mf.start()]
        nums=re.sub(r"\D","",between)
        if nums: pos=nums
    out["passing_positions_raw"]=pos
    # Preserve unambiguous call positions as a structured list. Values >=10 are
    # kept when separators survived the HTML table normalization.
    calls=[]
    if mg and mf:
        between=s[mg.end():mf.start()]
        calls=[int(z) for z in re.findall(r"(?<!\d)(\d{1,2})(?!\d)",between)]
        if len(calls)==1 and pos and len(str(pos))>2:
            calls=[]
        if calls:
            out["passing_positions_parser"]="CORNER-LIST-SEPARATED-v2"
        if not calls and pos and str(pos).isdigit():
            # The official card concatenates corner calls without separators
            # ("1515" = 15-15, "119" = 11-9). Splitting per digit corrupted
            # every call >=10. Decode only when the segmentation is unique
            # under the field-size bound and the smallest-movement criterion.
            calls=decode_passing_positions(str(pos),out.get("field_size")) or []
            if calls:
                out["passing_positions_parser"]="CONCATENATED-DECODED-v2"
    out["passing_positions"]=calls
    # Recent rider is the text between popularity and assigned weight.
    jm=re.search(r"番人気\s+(.+?)\s+\d{2}(?:\.\d+)?\s*kg",s)
    out["jockey"]=jm.group(1).strip() if jm else None
    # class text between venue and finish, retained for future registered evaluator.
    if m:=re.search(r"\d{1,2}日\s+[^\s]+\s+(.*?)\s+\d+\s*着",s):
        out["race_class_text"]=m.group(1).strip()
    return out

def parse_race_card_detail(raw:bytes,content_type:str="")->Dict[str,Any]:
    decoded=_decode(raw,content_type)
    # Corner calls are separate <li> items; keep a separator so tag stripping
    # cannot concatenate "10","10","1","1" into the ambiguous "101011".
    decoded=re.sub(r'(<div class="corner_list">.*?</div>)',
                   lambda m:re.sub(r"</li>"," </li>",m.group(1)),decoded,flags=re.S)
    token_by_name={}
    for token,label in re.findall(r'<a[^>]+href=["\']/JRADB/accessU\.html\?CNAME=([^"\']+)["\'][^>]*>(.*?)</a>',decoded,re.I|re.S):
        name=re.sub(r"<[^>]+>","",html.unescape(label))
        name=re.sub(r"\s+","",name).strip()
        if name:token_by_name[name]=urllib.parse.unquote(token)

    # Capture current rider/trainer profile tokens directly from the current
    # official JRA race-card HTML. Horse-history tokens are historical and can
    # legitimately refer to a different rider/trainer; using them as the sole
    # lookup source caused current-person stats to resolve 0/N on live cards.
    def _person_token_map(page:str):
        out={}
        pat=r'<a([^>]*)>(.*?)</a>'
        for attrs,label in re.findall(pat,decoded,re.I|re.S):
            if page.lower() not in str(attrs).lower():
                continue
            token=None
            if "CNAME=" in attrs:
                tail=attrs.split("CNAME=",1)[1]
                token=re.split(r"[&\"'<>\s]+",tail,1)[0]
            if not token and re.search(r"doAction",attrs,re.I):
                m_action=re.search(
                    r"""doAction\(\s*['"]([^'"]+)['"]\s*,\s*['"]([^'"]+)['"]\s*\)""",
                    attrs,re.I
                )
                if m_action and page.lower()+".html" in m_action.group(1).lower():
                    token=m_action.group(2)
            if not token:
                continue
            token=urllib.parse.unquote(str(token))
            label_txt=re.sub(r"<[^>]+>","",html.unescape(label))
            key=re.sub(r"[▲△◇☆★\s]+","",label_txt).strip()
            if key and key not in out:
                out[key]=token
        return out
    jockey_token_by_name=_person_token_map("accessK")
    trainer_token_by_name=_person_token_map("accessC")
    table=None
    extractor=_DetailTableExtractor()
    extractor.feed(decoded)
    for t in extractor.tables:
        if not t: continue
        h=[_norm(x) for x in t[0]]
        if "馬番" in h and any("馬名" in x for x in h) and any("前走" in x for x in h):
            table=t; break
    if table is None: raise ValueError("JRA_DETAIL_RUNNER_TABLE_NOT_FOUND")
    headers=[_norm(x) for x in table[0]]
    no_i=headers.index("馬番")
    identity_i=next(i for i,x in enumerate(headers) if "馬名" in x)
    person_i=next(i for i,x in enumerate(headers) if "性齢" in x and "騎手" in x)
    run_indices=[i for i,x in enumerate(headers) if x in {"前走","前々走","3走前","4走前"}]
    runners=[]
    for row in table[1:]:
        if no_i>=len(row):continue
        no=_num(row[no_i])
        ident=_parse_identity(row[identity_i] if identity_i<len(row) else "")
        # Previous-run scratches are history, not the current runner status.
        current_cells=[_norm(z) for i,z in enumerate(row) if i not in run_indices]
        cancelled=any("出走取消" in z or z=="取消" for z in current_cells)
        excluded=any("競走除外" in z or z=="除外" for z in current_cells)
        if cancelled and excluded:raise ValueError("JRA_CURRENT_RUNNER_STATUS_AMBIGUOUS")
        status="CANCELLED" if cancelled else "EXCLUDED" if excluded else "ACTIVE"
        if no is None:
            if not ident.get('horse_name'):continue
            if status=='ACTIVE':raise ValueError('JRA_DETAIL_RUNNER_NUMBER_MISSING')
            # Only this row's exact official identity link may own an unnumbered scratch.
            horse_links=extractor.horse_cells.get(id(row),{}).get(identity_i,[])
            if (len(horse_links)!=1
                    or horse_links[0][0]!=re.sub(r'\s+','',ident['horse_name'])):
                raise ValueError('JRA_DETAIL_CANCELLED_IDENTITY_AMBIGUOUS')
        elif no<1 or no>18:
            raise ValueError('JRA_DETAIL_RUNNER_NUMBER_INVALID')
        person=_parse_current_person(row[person_i] if person_i<len(row) else "")
        # The person cell may append the official pre-rating (e.g. 110 M).
        # Its current-rider link owns the rider label/token; rating text is
        # retained in raw but cannot become part of the current rider's name.
        links=set(extractor.jockey_cells.get(id(row),{}).get(person_i,[]))
        rider=next(iter(links)) if len(links)==1 else None
        if rider:
            current_key=re.sub(r"[▲△◇☆★\s]+","",str(person.get('jockey') or ''))
            label_key=re.sub(r"[▲△◇☆★\s]+","",rider[0])
            if current_key!=label_key:person['jockey']=rider[0]
        frame_no=_num(row[0]) if len(row)>0 else None
        recent=[]
        for i in run_indices:
            x=_parse_recent(row[i] if i<len(row) else "")
            if x:recent.append(x)
        cname=re.sub(r"\s+","",str(ident.get("horse_name") or "")).strip()
        jkey=re.sub(r"[▲△◇☆★\s]+","",str(person.get("jockey") or "")).strip()
        tkey=re.sub(r"[▲△◇☆★\s]+","",str(ident.get("trainer") or "")).strip()
        runners.append({"runner_id":str(no) if no is not None else None,"horse_no":no,"frame_no":frame_no,"status":status,
                        "horse_profile_token":horse_links[0][1] if no is None else token_by_name.get(cname),
                        "jockey_profile_token":rider[1] if rider else jockey_token_by_name.get(jkey),
                        "trainer_profile_token":trainer_token_by_name.get(tkey),
                        **ident,**person,"recent_runs":recent})
    if not runners: raise ValueError("JRA_DETAIL_RUNNERS_EMPTY")
    weather=None; going=None; going_surface=None
    # Official markup: <span class="cap">天候</span><span class="txt">晴</span>
    # and <span class="cap">ダート</span><span class="txt">良</span>.
    mw=re.search(r'class="cap">\s*天候\s*</span>\s*<span class="txt">\s*([^<\s]+)',decoded) \
        or re.search(r"天候\s*[:：]?\s*([^\s<]+)",decoded)
    if mw: weather=mw.group(1)
    mgc=re.search(r'class="cap">\s*(芝|ダート|ダ)\s*</span>\s*<span class="txt">\s*(良|稍重|重|不良)',decoded) \
        or re.search(r"(芝|ダート|ダ)\s*[:：]?\s*(良|稍重|重|不良)",decoded)
    if mgc:
        going_surface=mgc.group(1); going=mgc.group(2)
    observed_context = parse_detail_race_context(raw, content_type)
    if observed_context:
        # Prefer the printed race context, but never erase an observed value
        # with an absent one.
        weather=observed_context["weather"] or weather
        if observed_context["going"]:
            going=observed_context["going"]
            going_surface=observed_context["surface"]
    out={"profile":PROFILE,"official":True,"production_fact_authority":True,"runner_count":len(runners),"runners":runners,
         "race_context":observed_context,
         "race_environment":{"weather":weather,"going":going,"going_surface":going_surface}}
    out["sha256"]=sha_obj({k:v for k,v in out.items() if k!="sha256"})
    return out

EQUIPMENT_PROFILE="KM-JRA-OFFICIAL-EQUIPMENT-DECLARATION-v1.0-20261114"


def parse_equipment_declarations(raw:bytes,content_type:str="",*,active_numbers=None)->Dict[str,Any]:
    """Official blinker declarations printed on the JRA detailed race card.

    Fact extraction only: ``blinker_declared`` says the official card shows the
    ``horse_icon blinker`` mark in that runner's 馬番 cell.  It is not an effect
    score.  Absence means "not declared on this official card" only when every
    expected horse number cell was found; otherwise the runner stays UNKNOWN.
    Other gear (cheek pieces, hoods...) is not printed and is never inferred.
    """
    decoded=_decode(raw,content_type)
    cells=re.findall(r'<td class="num">\s*(\d{1,2})(.*?)</td>',decoded,re.S)
    seen={}
    for number,rest in cells:
        no=int(number)
        if not 1<=no<=18:continue
        mark=bool(re.search(r'class="horse_icon blinker"',rest))
        if no in seen and seen[no]!=mark:
            raise ValueError("JRA_EQUIPMENT_DECLARATION_CONFLICT:"+str(no))
        seen[no]=mark
    expected=set(int(x) for x in active_numbers) if active_numbers is not None else set(seen)
    complete=bool(expected) and expected<=set(seen)
    runners={}
    for no in sorted(expected):
        if no in seen and seen[no]:
            state="DECLARED"
        elif no in seen and complete:
            state="NOT_DECLARED_ON_OFFICIAL_CARD"
        else:
            state="UNKNOWN"
        runners[str(no)]={"horse_no":no,"blinker_declared":True if state=="DECLARED" else (False if state.startswith("NOT_") else None),
                          "state":state}
    out={"profile":EQUIPMENT_PROFILE,"official":True,"production_fact_authority":True,
         "fact_only":True,"effect_score_authority":False,"complete":complete,
         "declared_count":sum(1 for r in runners.values() if r["state"]=="DECLARED"),
         "runners":runners}
    out["sha256"]=sha_obj({k:v for k,v in out.items() if k!="sha256"})
    return out


def _cancelled_numbers_from_target_pdf(artifact,detail,snap,race_no):
    """Recover printed scratch numbers when legacy PDF parsing selected a peer race.

    An independently numbered row must prove the horse-number column before
    a scratch's printed number can be consumed. Frame/order/gap inference is
    never used. The existing strict column proof then verifies every name.
    """
    import base64,gzip,fitz
    try:
        from .jra_official_pdf import _column_clip_for_race,reconcile_pdf_column_with_detail
    except ImportError:
        from jra_official_pdf import _column_clip_for_race,reconcile_pdf_column_with_detail
    if not snap.get('raw_gzip_b64'):
        raise ValueError('JRA_CANCELLED_NUMBER_PDF_RAW_REQUIRED')
    try:
        raw=gzip.decompress(base64.b64decode(str(snap['raw_gzip_b64'])))
    except Exception as exc:
        raise ValueError('JRA_CANCELLED_NUMBER_PDF_RAW_INVALID') from exc
    if hashlib.sha256(raw).hexdigest()!=snap.get('raw_sha256'):
        raise ValueError('JRA_CANCELLED_NUMBER_PDF_RAW_HASH_MISMATCH')
    rows=[dict(r) for r in detail.get('runners') or []]
    proofs={}
    with fitz.open(stream=raw,filetype='pdf') as doc:
        for row in rows:
            if row.get('horse_no') is not None:continue
            name=re.sub(r'\s+','',str(row.get('horse_name') or ''))
            if (row.get('status') not in {'CANCELLED','EXCLUDED'}
                    or not re.fullmatch(r'pw01dud[0-9]+/[0-9A-Fa-f]{2}',str(row.get('horse_profile_token') or ''))):
                raise ValueError('JRA_CANCELLED_NUMBER_EXPLICIT_IDENTITY_REQUIRED')
            anchors=[]
            for page_no,page in enumerate(doc,1):
                clip=_column_clip_for_race(page,int(race_no))
                if clip is None:continue
                words=[w for w in page.get_text('words') if clip.contains(fitz.Rect(w[:4]))]
                for word in words:
                    if re.sub(r'\s+','',str(word[4]))==name:
                        anchors.append((page_no,word,words))
            if len(anchors)!=1:raise ValueError('JRA_CANCELLED_NUMBER_PDF_NAME_ANCHOR_AMBIGUOUS')
            page_no,anchor,words=anchors[0]
            # A sole frame glyph also lies to the left of a horse name. Learn
            # the printed horse-number column from at least two other, already
            # explicitly numbered DETAIL identities; never from this scratch.
            witnesses=[]
            for known in rows:
                known_no=known.get('horse_no')
                if type(known_no) is not int or known.get('status')!='ACTIVE':continue
                known_name=re.sub(r'\s+','',str(known.get('horse_name') or ''))
                known_anchors=[w for w in words if re.sub(r'\s+','',str(w[4]))==known_name]
                if len(known_anchors)!=1:continue
                ka=known_anchors[0]
                matches=[]
                for w in words:
                    hit=re.fullmatch(r'(?:白|黒|赤|青|黄|緑|橙|桃)?([1-9]|1[0-8])',str(w[4]))
                    if (hit and int(hit.group(1))==known_no and 0<=ka[0]-w[2]<=40
                            and min(ka[3],w[3])>max(ka[1],w[1])):matches.append(w)
                if len(matches)==1:
                    witnesses.append({'horse_no':known_no,'frame_no':known.get('frame_no'),
                                      'number_bbox':list(matches[0][:4])})
            if (len({w['horse_no'] for w in witnesses})<2
                    or not any(type(w['frame_no']) is int and w['horse_no']!=w['frame_no']
                               for w in witnesses)):
                raise ValueError('JRA_CANCELLED_NUMBER_PDF_NUMBER_COLUMN_UNPROVEN')
            edges=sorted(w['number_bbox'][2] for w in witnesses)
            if edges[-1]-edges[0]>3.0:
                raise ValueError('JRA_CANCELLED_NUMBER_PDF_NUMBER_COLUMN_AMBIGUOUS')
            edge=edges[len(edges)//2]
            numbers=[]
            for word in words:
                match=re.fullmatch(r'(?:白|黒|赤|青|黄|緑|橙|桃)?([1-9]|1[0-8])',str(word[4]))
                if (match and abs(word[2]-edge)<=3.0 and 0<=anchor[0]-word[2]<=40
                        and min(anchor[3],word[3])>max(anchor[1],word[1])):
                    numbers.append((int(match.group(1)),word))
            if len(numbers)!=1:raise ValueError('JRA_CANCELLED_NUMBER_PDF_PRINTED_NUMBER_AMBIGUOUS')
            no,word=numbers[0]
            row.update(horse_no=no,runner_id=str(no))
            proofs[name]={'method':'EXPLICIT_SAME_RACE_PDF_PRINTED_NUMBER',
                          'pdf_page_number':page_no,'printed_number':str(word[4]),
                          'number_bbox':list(word[:4]),'name_bbox':list(anchor[:4]),
                          'number_column_witnesses':witnesses}
    declared,_=runner_universes_from_detail({**detail,'runners':rows})
    recovered,diag=reconcile_pdf_column_with_detail(artifact,int(race_no),declared)
    return recovered,proofs,diag


def resolve_cancelled_runner_numbers(artifact:Dict[str,Any],*,meeting_key:str)->Dict[str,Any]:
    """Bind unnumbered scratches to the same-race PDF, never frame/order.

    Only new SOURCE acquisition calls this. Without complete one-to-one official
    identity agreement, unresolved detail rows cannot form a runner universe.
    """
    detail=artifact.get('jra_official_race_card_detail') or {}
    rows=detail.get('runners') or []
    if not any(r.get('horse_no') is None for r in rows):return artifact
    try:
        from .jra_observed_context import resolve_observed_context
        from .jra_official_pdf import official_pdf_url
    except ImportError:
        from jra_observed_context import resolve_observed_context
        from jra_official_pdf import official_pdf_url
    context=resolve_observed_context(artifact)
    if context.get('context_source')!='JRA_OFFICIAL_DETAILED_CARD':
        raise ValueError('JRA_CANCELLED_NUMBER_DETAIL_EVIDENCE_REQUIRED')
    pdf=artifact.get('jra_official_pdf_runner_universe') or {}
    missing_pdf_view=not pdf
    expected_url=official_pdf_url(context['race_date'],context['venue_id'],meeting_key)
    if not missing_pdf_view and (pdf.get('source_id')!='JRA-OFFICIAL-RACE-PDF'
            or pdf.get('race_no')!=context['race_no']
            or pdf.get('official_pdf_url')!=expected_url
            or pdf.get('runner_universe_sha256')!=sha_obj({k:v for k,v in pdf.items() if k!='runner_universe_sha256'})):
        raise ValueError('JRA_CANCELLED_NUMBER_PDF_IDENTITY_INVALID')
    snapshots=[s for s in artifact.get('sources') or []
               if s.get('source_id')=='JRA-OFFICIAL-RACE-PDF']
    # The existing strict reconciler uses the first PDF. Refuse competing
    # revisions rather than verify one snapshot and consume a different one.
    if (len(snapshots)!=1 or (not missing_pdf_view
            and snapshots[0].get('snapshot_sha256')!=pdf.get('source_snapshot_sha256'))):
        raise ValueError('JRA_CANCELLED_NUMBER_PDF_SNAPSHOT_REQUIRED')
    snap=snapshots[0]
    if (snap.get('official') is not True or snap.get('authority')!='JRA_OFFICIAL'
            or snap.get('cutoff_relation')!='PRE_CUTOFF'
            or (missing_pdf_view and snap.get('snapshot_sha256')!=sha_obj({k:v for k,v in snap.items() if k!='snapshot_sha256'}))
            or (not missing_pdf_view and snap.get('raw_sha256')!=pdf.get('raw_sha256'))
            or snap.get('final_url')!=expected_url):
        raise ValueError('JRA_CANCELLED_NUMBER_PDF_EVIDENCE_INVALID')
    if missing_pdf_view:
        try:
            acquired=datetime.datetime.fromisoformat(str(snap.get('fetched_at') or '').replace('Z','+00:00'))
            cutoff=datetime.datetime.fromisoformat(str(artifact.get('prediction_cutoff') or '').replace('Z','+00:00'))
            if acquired.tzinfo is None or cutoff.tzinfo is None or acquired>cutoff:
                raise ValueError('AFTER_TARGET_CUTOFF')
        except (TypeError,ValueError) as exc:
            raise ValueError('JRA_CANCELLED_NUMBER_PDF_TARGET_TEMPORAL_BINDING_REQUIRED') from exc
    recovery_proofs={};recovery_diag=None
    pdf_names={re.sub(r'\s+','',str(r.get('name') or '')) for r in pdf.get('runners') or []}
    detail_names={re.sub(r'\s+','',str(r.get('horse_name') or '')) for r in rows}
    if pdf_names!=detail_names or pdf.get('pdf_multi_race_page_fallback'):
        pdf,recovery_proofs,recovery_diag=_cancelled_numbers_from_target_pdf(artifact,detail,snap,context['race_no'])
    names={};numbers=set()
    for row in pdf.get('runners') or []:
        name=re.sub(r'\s+','',str(row.get('name') or ''));no=row.get('horse_no')
        if not name or name in names or type(no) is not int or not 1<=no<=18 or no in numbers:
            raise ValueError('JRA_CANCELLED_NUMBER_PDF_IDENTITY_AMBIGUOUS')
        names[name]=no;numbers.add(no)
    if len(rows)!=len(names) or len(rows)!=pdf.get('runner_count'):
        raise ValueError('JRA_CANCELLED_NUMBER_DECLARED_COUNT_MISMATCH')
    seen_names=set();seen_numbers=set();seen_profiles=set();resolved=[]
    for row in rows:
        name=re.sub(r'\s+','',str(row.get('horse_name') or ''))
        profile=row.get('horse_profile_token');no=row.get('horse_no')
        if name not in names or name in seen_names:
            raise ValueError('JRA_CANCELLED_NUMBER_DETAIL_IDENTITY_AMBIGUOUS')
        if profile and profile in seen_profiles:
            raise ValueError('JRA_CANCELLED_NUMBER_PROFILE_AMBIGUOUS')
        if row.get('status') not in {'ACTIVE','CANCELLED','EXCLUDED'}:
            raise ValueError('JRA_CANCELLED_NUMBER_STATUS_INVALID')
        current=dict(row)
        if no is None:
            if (row.get('status') not in {'CANCELLED','EXCLUDED'}
                    or not re.fullmatch(r'pw01dud[0-9]+/[0-9A-Fa-f]{2}',str(profile or ''))):
                raise ValueError('JRA_CANCELLED_NUMBER_EXPLICIT_IDENTITY_REQUIRED')
            no=names[name]
            current.update(horse_no=no,runner_id=str(no),horse_number_binding={
                'method':'EXACT_UNIQUE_SAME_RACE_OFFICIAL_NAME',
                'horse_name':name,'horse_profile_token':profile,
                'detail_source_snapshot_sha256':detail['source_snapshot_sha256'],
                'pdf_source_snapshot_sha256':pdf['source_snapshot_sha256']})
            if name in recovery_proofs:
                current['horse_number_binding'].update(recovery_proofs[name],
                    strict_pdf_column_proof_sha256=recovery_diag['sha256'])
        if type(no) is not int or no!=names[name] or no in seen_numbers:
            raise ValueError('JRA_CANCELLED_NUMBER_NUMERIC_IDENTITY_CONFLICT')
        seen_names.add(name);seen_numbers.add(no)
        if profile:seen_profiles.add(profile)
        resolved.append(current)
    # Commit the derived view only after every identity has been proven.
    bound={**detail,'runners':resolved}
    bound['sha256']=sha_obj({k:v for k,v in bound.items() if k!='sha256'})
    artifact['jra_official_race_card_detail']=bound
    artifact['jra_official_race_card_detail_sha256']=sha_obj(bound)
    if missing_pdf_view:
        # Only a fully verified target-column Raw/name/printed-number proof
        # reaches this point. Let the existing caller reconcile cancellations
        # and create the Active universe; no failed legacy view is fabricated.
        artifact['jra_official_pdf_runner_universe']=pdf
        artifact['jra_official_pdf_runner_universe_sha256']=sha_obj(pdf)
        artifact['jra_declared_runner_universe']={**pdf,'universe_type':'DECLARED'}
        artifact['jra_official_runner_universe']=pdf
        artifact['jra_official_runner_universe_sha256']=sha_obj(pdf)
        artifact['official_runner_universe']=pdf
        artifact['official_runner_universe_sha256']=pdf['runner_universe_sha256']
    return artifact


def fetch_and_enrich_race_card_detail(artifact:Dict[str,Any],prediction_cutoff:str,*,race_date:str,meeting_key:str,race_no:int)->Dict[str,Any]:
    raw,headers,final,tokens=_discover_and_fetch(race_date,meeting_key,race_no,prediction_cutoff)
    spec={"source_id":"JRA-OFFICIAL-RACE-CARD-DETAIL","source_class":"OFFICIAL_JRA_RACE_CARD_DETAIL","authority":"JRA_OFFICIAL",
          "priority":125,"official":True,"required":False,"url":BASE+"/JRADB/accessD.html","extract":[]}
    snap,errs=snapshot_from_bytes(spec,raw,final_url=final,status_code=200,headers=headers,fetched_at=utcnow(),prediction_cutoff=prediction_cutoff)
    if snap.get("cutoff_relation")=="POST_CUTOFF":
        raise ValueError("JRA_DETAIL_POST_CUTOFF")
    if errs: raise ValueError("JRA_DETAIL_SNAPSHOT_ERROR:"+"|".join(errs))
    detail=parse_race_card_detail(raw,headers.get("content-type",""))
    detail["navigation_tokens_sha256"]=hashlib.sha256(str(tokens).encode()).hexdigest()
    detail["source_snapshot_sha256"]=snap["snapshot_sha256"]
    # Keep a rejected DETAIL candidate out of the caller's reconciliation.
    artifact=dict(artifact)
    artifact["sources"]=list(artifact.get("sources") or [])+[snap]
    artifact["jra_official_race_card_detail"]=detail
    artifact["jra_official_race_card_detail_sha256"]=sha_obj(detail)
    try:
        equipment=parse_equipment_declarations(raw,headers.get("content-type",""),
            active_numbers=[r["horse_no"] for r in detail["runners"] if r.get("horse_no") is not None])
        equipment["source_snapshot_sha256"]=snap["snapshot_sha256"]
        artifact["jra_official_equipment_declarations"]=equipment
        artifact["jra_official_equipment_declarations_sha256"]=sha_obj(equipment)
    except ValueError as exc:
        artifact.setdefault("warnings",[]).append("JRA_EQUIPMENT_DECLARATIONS_UNAVAILABLE:"+str(exc)[:200])
    try:
        from .jra_observed_context import bind_observed_context
    except ImportError:
        from jra_observed_context import bind_observed_context
    artifact=bind_observed_context(artifact)
    return resolve_cancelled_runner_numbers(artifact,meeting_key=meeting_key)


def fetch_race_card_reobservation(prediction_cutoff:str,*,race_date:str,meeting_key:str,race_no:int)->Tuple[Dict[str,Any],Dict[str,Any]]:
    """Second, later fetch of the same official JRADB detailed card.

    Used only for the temporally ordered market/going re-observation (AKI-JRA
    v2.1 external_state). Kept under its own source_id so the primary detail
    snapshot that binds race context and the Runner Universe stays unique.
    """
    raw,headers,final,_tokens=_discover_and_fetch(race_date,meeting_key,race_no,prediction_cutoff)
    spec={"source_id":"JRA-OFFICIAL-RACE-CARD-DETAIL-REOBSERVATION","source_class":"OFFICIAL_JRA_RACE_CARD_DETAIL",
          "authority":"JRA_OFFICIAL","priority":125,"official":True,"required":False,
          "url":BASE+"/JRADB/accessD.html","extract":[]}
    snap,errs=snapshot_from_bytes(spec,raw,final_url=final,status_code=200,headers=headers,fetched_at=utcnow(),prediction_cutoff=prediction_cutoff)
    if snap.get("cutoff_relation")=="POST_CUTOFF":
        raise ValueError("JRA_DETAIL_REOBSERVATION_POST_CUTOFF")
    if errs: raise ValueError("JRA_DETAIL_REOBSERVATION_SNAPSHOT_ERROR:"+"|".join(errs))
    detail=parse_race_card_detail(raw,headers.get("content-type",""))
    detail["source_snapshot_sha256"]=snap["snapshot_sha256"]
    return detail,snap


def runner_universes_from_detail(detail:Dict[str,Any])->Tuple[Dict[str,Any],Dict[str,Any]]:
    runners=[]
    for x in detail.get("runners") or []:
        if x.get('horse_no') is None:raise ValueError('JRA_DETAIL_RUNNER_NUMBER_UNRESOLVED')
        name=str(x.get("horse_name") or "").strip()
        if not name: continue
        runners.append({
            "runner_id":str(x.get("runner_id") or x.get("horse_no")),
            "horse_no":int(x.get("horse_no")),
            "frame_no":x.get("frame_no"),
            "name":name,
            "canonical_name":re.sub(r"\s+","",name),
            "status":str(x.get("status") or "ACTIVE"),
            "sex":x.get("sex"),
            "age":x.get("age"),
            "assigned_weight":x.get("assigned_weight"),
            "jockey":x.get("jockey"),
            "body_weight":x.get("current_body_weight"),
            "body_weight_change":x.get("current_body_weight_change"),
            "source":"JRA_OFFICIAL_JRADB_DETAIL",
        })
    if not runners:
        raise ValueError("JRA_DETAIL_RUNNER_UNIVERSE_EMPTY")
    declared={
        "profile":"KM-JRA-OFFICIAL-DETAIL-RUNNER-UNIVERSE-v1.0-20260926",
        "source_id":"JRA-OFFICIAL-RACE-CARD-DETAIL",
        "source_snapshot_sha256":detail.get("source_snapshot_sha256"),
        "universe_type":"DECLARED",
        "runner_count":len(runners),
        "runners":runners,
    }
    declared["runner_universe_sha256"]=sha_obj(declared)
    active=[x for x in runners if x.get("status")=="ACTIVE"]
    active_u={**declared,"universe_type":"ACTIVE","runner_count":len(active),"runners":active}
    active_u["runner_universe_sha256"]=sha_obj(active_u)
    return declared,active_u
