from __future__ import annotations
import base64, datetime, gzip, hashlib, json, re, unicodedata, urllib.request
from typing import Any, Dict, List, Tuple
import fitz

from source_acquisition import (
    _SafeRedirect, sha_obj, snapshot_from_bytes, utcnow, validate_public_url
)
try:
    from . import jra_official_access_retry as _access_retry
except ImportError:
    import jra_official_access_retry as _access_retry


PROFILE="KM-JRA-OFFICIAL-PDF-RUNNER-UNIVERSE-v1.3-20260927"
SLUGS={
    "SPP":"sapporo","HKD":"hakodate","FKS":"fukushima","NGT":"niigata","TKY":"tokyo",
    "NKY":"nakayama","CHK":"chukyo","KYO":"kyoto","HSN":"hanshin","KKR":"kokura",
}
ALIASES={"SAP":"SPP","HAK":"HKD","NII":"NGT","TOK":"TKY","CHU":"CHK","KOK":"KKR"}
FRAME_COLOR={"白":1,"黒":2,"赤":3,"青":4,"黄":5,"緑":6,"橙":7,"桃":8}

def _venue(v:Any)->str:
    x=str(v or "").upper().strip()
    return ALIASES.get(x,x)

def official_pdf_url(race_date:str, venue_id:str, meeting_key:str)->str:
    key=re.sub(r"\D","",str(meeting_key or ""))
    if not re.fullmatch(r"\d{10}",key):
        raise ValueError("JRA_MEETING_KEY_INVALID")
    venue=_venue(venue_id)
    if venue not in SLUGS:
        raise ValueError("JRA_VENUE_ID_UNSUPPORTED:"+venue)
    code,year,meeting,day=key[:2],key[2:6],key[6:8],key[8:10]
    expected={"SPP":"01","HKD":"02","FKS":"03","NGT":"04","TKY":"05","NKY":"06","CHK":"07","KYO":"08","HSN":"09","KKR":"10"}[venue]
    if code!=expected:
        raise ValueError("JRA_MEETING_KEY_VENUE_MISMATCH")
    d=datetime.date.fromisoformat(str(race_date).replace("/","-"))
    if str(d.year)!=year:
        raise ValueError("JRA_MEETING_KEY_YEAR_MISMATCH")
    return f"https://www.jra.go.jp/keiba/rpdf/pdf/{d.strftime('%Y%m%d')}-{meeting}{SLUGS[venue]}{day}.pdf"

def _clean_line(v:Any)->str:
    s=str(v or "").replace("\u3000"," ").strip()
    return re.sub(r"[\x00-\x1f\x7f]","",s).strip()

def _kana_name(v:Any)->bool:
    s=re.sub(r"\s+","",_clean_line(v))
    return bool(s and re.fullmatch(r"[ァ-ヶー・ヴヷヸヹヺ]+",s))

def _expected_count(lines:List[str], header_idx:int)->int|None:
    for i in range(header_idx-1,max(-1,header_idx-12),-1):
        m=re.search(r"[（(]\s*(\d{1,2})\s*頭\s*[）)]",lines[i])
        if m:
            return int(m.group(1))
    return None

def _race_header_priority(line:Any,race_no:int)->int|None:
    # Live JRA PDFs can emit the race label as either "10R" or "R4 <race name>"
    # depending on page/layout text extraction. Prefer the explicit R<n> form
    # because a bare <n>R token can also appear accidentally inside column text.
    s=re.sub(r"\s+","",_clean_line(line)).upper()
    n=str(int(race_no))
    if re.match(rf"^R{re.escape(n)}(?:$|[^0-9])",s):
        return 0
    if re.match(rf"^{re.escape(n)}R(?:$|[^0-9])",s):
        return 1
    return None

def _race_label_number(v:Any)->int|None:
    s=re.sub(r"\s+","",_clean_line(v)).upper()
    m=re.fullmatch(r"R(\d{1,2})",s)
    if m:return int(m.group(1))
    m=re.fullmatch(r"(\d{1,2})R",s)
    if m:return int(m.group(1))
    return None

def _printed_runner_table_bounds(page, peers, position):
    """Find the printed peer table boundaries, including staggered race headings."""
    if len(peers) < 2 or not hasattr(page, 'get_drawings'):
        return None
    spacing = min(right['x0']-left['x0'] for left,right in zip(peers,peers[1:]))
    if spacing < 40:
        return None
    rules = [[] for _ in peers]
    for drawing in page.get_drawings():
        for item in drawing['items']:
            if item[0] != 'l':
                continue
            a,b = item[1:]
            x0,x1 = sorted((a.x,b.x))
            if abs(a.y-b.y) > .5 or not .7*spacing <= x1-x0 < spacing:
                continue
            for index, label in enumerate(peers):
                if (0 <= label['x0']-x0 <= 18 and 10 <= a.y-label['yc'] <= max(100,.5*spacing)
                        and (index+1 == len(peers) or x1 < peers[index+1]['x0'])):
                    rules[index].append((a.y,x0,x1))
    for y,left,right in sorted(rules[position]):
        if all(any(abs(y-rule_y) <= 1 for rule_y,_,_ in group) for group in rules):
            # Include glyphs touching the outline. The peer check establishes
            # the adjacent columns independently of the target's DETAIL names.
            return left-.5,right+.5
    if all(rules):
        # WIN5 and similar headings move their own table down. The anchored,
        # equal-width top rules of every peer still prove the columns.
        tops = [min(group) for group in rules]
        widths = [right-left for _,left,right in tops]
        if max(widths)-min(widths) <= 1:
            _,left,right = tops[position]
            return left-.5,right+.5
    return None


def _column_clip_for_race(page:Any,race_no:int,*,printed_table=False):
    words=list(page.get_text("words") or [])
    labels=[]
    for w in words:
        if len(w)<5:continue
        no=_race_label_number(w[4])
        if no is None:continue
        x0,y0,x1,y1=map(float,w[:4])
        labels.append({"race_no":no,"x0":x0,"y0":y0,"x1":x1,"y1":y1,
                       "xc":(x0+x1)/2.0,"yc":(y0+y1)/2.0})
    targets=[x for x in labels if int(x["race_no"])==int(race_no)]
    if not targets:
        return None
    # Race headers sharing the same page row define the JRA multi-column layout.
    # Pick the target that has the largest same-row peer set.
    ranked=[]
    for t in targets:
        peers=[x for x in labels if abs(x["yc"]-t["yc"])<=18.0]
        ranked.append((len(peers),t,peers))
    _,target,peers=max(ranked,key=lambda z:z[0])
    peers=sorted(peers,key=lambda x:x["xc"])
    centers=[x["xc"] for x in peers]
    pos=min(range(len(peers)),key=lambda i:abs(peers[i]["xc"]-target["xc"]))
    left=float(page.rect.x0) if pos==0 else (centers[pos-1]+centers[pos])/2.0
    right=float(page.rect.x1) if pos==len(peers)-1 else (centers[pos]+centers[pos+1])/2.0
    if printed_table:
        bounds=_printed_runner_table_bounds(page,peers,pos)
        if bounds is None:
            return None
        left,right=bounds
    if right-left < 40:
        return None

    # JRA race-card PDF pages may use a multi-row grid (for example R5/R6 on
    # the upper row and later races below).  An X-only clip therefore leaks a
    # later race from the same column into the target race block.  Bound the
    # clip vertically at midpoints between race headers in the same column.
    same_col=sorted(
        [x for x in labels if left <= x["xc"] <= right],
        key=lambda x:x["yc"]
    )
    above=[x for x in same_col if x["yc"] < target["yc"]-18.0]
    below=[x for x in same_col if x["yc"] > target["yc"]+18.0]
    top=float(page.rect.y0) if not above else (above[-1]["yc"]+target["yc"])/2.0
    bottom=float(page.rect.y1) if not below else (target["yc"]+below[0]["yc"])/2.0
    if bottom-top < 60:
        return None
    return fitz.Rect(left,top,right,bottom)

def parse_runner_universe_from_doc(doc:Any,race_no:int)->Dict[str,Any]:
    errors=[]
    for page_index,page in enumerate(doc):
        clip=_column_clip_for_race(page,int(race_no))
        if clip is None:
            continue
        # sort=True restores natural top-to-bottom order inside a single race column.
        text=page.get_text("text",clip=clip,sort=True)
        try:
            out=parse_runner_universe_from_pages([text],int(race_no))
            out["pdf_page_number"]=page_index+1
            out["pdf_column_clip"]=[round(float(clip.x0),3),round(float(clip.y0),3),
                                    round(float(clip.x1),3),round(float(clip.y1),3)]
            return out
        except Exception as exc:
            errors.append(type(exc).__name__+":"+str(exc))
    if errors:
        raise ValueError("JRA_OFFICIAL_PDF_COLUMN_PARSE_FAILED:"+"|".join(errors))
    raise ValueError("JRA_OFFICIAL_PDF_RACE_COLUMN_NOT_FOUND")

def parse_runner_universe_from_pages(pages:List[str], race_no:int)->Dict[str,Any]:
    candidates=[]
    for page_no,text in enumerate(pages,1):
        lines=[_clean_line(x) for x in str(text or "").splitlines()]
        for i,line in enumerate(lines):
            pri=_race_header_priority(line,int(race_no))
            if pri is None:
                continue
            count=_expected_count(lines,i)
            if count:
                candidates.append((pri,page_no,lines,i,count))
    if not candidates:
        raise ValueError("JRA_OFFICIAL_PDF_RACE_HEADER_NOT_FOUND")
    candidates.sort(key=lambda x:(x[0],x[1],x[3]))
    _,page_no,lines,header,count=candidates[0]
    end=len(lines)
    for i in range(header+1,len(lines)-1):
        if lines[i]=="コース" and lines[i+1]=="レコード":
            end=i
            break
    block=lines[header+1:end]
    markers=[i for i,x in enumerate(block) if re.search(r"（\d{4}年）",x)]
    if len(markers)<count:
        raise ValueError(f"JRA_OFFICIAL_PDF_RUNNER_MARKERS_SHORT:{len(markers)}<{count}")
    runners=[]
    for no,mi in enumerate(markers[:count],1):
        stop=markers[no] if no<count and no<len(markers) else len(block)
        pre=block[max(0,mi-10):mi]
        sex=None; age=None; assigned_weight=None; frame_no=None
        for x in reversed(pre):
            s=re.sub(r"\s+","",_clean_line(x))
            if not s:
                continue
            if frame_no is None and s in FRAME_COLOR:
                frame_no=FRAME_COLOR[s]
            if sex is None:
                sm=re.fullmatch(r"(牡|牝|騸|せん)(\d{1,2})",s)
                if sm:
                    sex=sm.group(1); age=int(sm.group(2))
            if assigned_weight is None:
                wm=re.search(r"(?:白|黒|赤|青|黄|緑|橙|桃|鹿|栗|芦|栃|粕).*?(\d{2}(?:\.\d+)?)$",s)
                if wm:
                    assigned_weight=float(wm.group(1))
        segment=block[mi+1:stop]
        name_parts=[]; name_end=None
        for j,x in enumerate(segment):
            s=re.sub(r"\s+","",_clean_line(x))
            if not s:
                continue
            if _kana_name(s):
                name_parts.append(s); name_end=j
                continue
            if name_parts:
                break
        name="".join(name_parts)
        if not name:
            raise ValueError(f"JRA_OFFICIAL_PDF_HORSE_NAME_MISSING:{no}")
        jockey_parts=[]
        if name_end is not None:
            for x in segment[name_end+1:name_end+7]:
                s=re.sub(r"\s+","",_clean_line(x))
                if not s:
                    continue
                if re.fullmatch(r"\d+",s) or re.search(r"[A-Za-z]",s):
                    if jockey_parts:
                        break
                    continue
                clean=re.sub(r"[0-9０-９,，.．].*$","",s)
                if clean and re.fullmatch(r"[一-龯々ヶぁ-んァ-ヶー・]+",clean):
                    jockey_parts.append(clean)
                    if len(jockey_parts)>=2:
                        break
        runners.append({
            "runner_id":str(no),"horse_no":no,"frame_no":frame_no,
            "name":name,"canonical_name":name,"status":"ACTIVE",
            "sex":sex,"age":age,"assigned_weight":assigned_weight,
            "jockey":"".join(jockey_parts[:2]) if jockey_parts else None,
            "body_weight":None,"body_weight_change":None,
            "source":"JRA_OFFICIAL_RACE_PDF",
        })
    if len(runners)!=count:
        raise ValueError("JRA_OFFICIAL_PDF_RUNNER_COUNT_MISMATCH")
    base={
        "profile":PROFILE,
        "source_id":"JRA-OFFICIAL-RACE-PDF",
        "pdf_page_number":page_no,
        "race_no":int(race_no),
        "declared_runner_count":count,
        "runner_count":len(runners),
        "runners":runners,
        "universe_type":"ACTIVE",
    }
    base["runner_universe_sha256"]=sha_obj(base)
    return base

def _split_name_geometry_proof(blocks, horse_no, name):
    """Exact name fragments on one baseline, bound to a printed horse number.

    Text sorting can put a neighbouring column's jockey between spaced name
    glyphs. Never concatenate page text: only the same block/baseline/font is
    eligible, and a unique nearby left-hand printed number must also agree.
    """
    normalize=lambda text:re.sub(r"\s+", "", unicodedata.normalize("NFKC", str(text)))
    expected=normalize(name)
    if not expected or not _kana_name(expected) or type(horse_no) is not int or not 1<=horse_no<=18:
        return None
    spans=[s for b in blocks if b.get('type')==0 for l in b.get('lines',[]) for s in l.get('spans',[])]
    def baseline(span):
        return float(span.get('origin',(0,span['bbox'][1]))[1])
    hits=[]
    for block in blocks:
        groups=[]
        for line in block.get('lines',[]):
            for span in line.get('spans',[]):
                text=normalize(span.get('text',''))
                if not text:continue
                group=next((g for g in groups if abs(baseline(g[0])-baseline(span))<=.5),None)
                if group is None:groups.append([span])
                else:group.append(span)
        runs=[]
        for baseline_spans in groups:
            run=[]
            for span in sorted(baseline_spans,key=lambda s:s['bbox'][0]):
                size=float(span['size'])
                if not _kana_name(normalize(span['text'])):
                    if run:runs.append(run)
                    run=[]
                    continue
                if run and (not -.5<=span['bbox'][0]-run[-1]['bbox'][2]<=1.5*size
                            or abs(float(run[0]['size'])-size)>.05*float(run[0]['size'])):
                    runs.append(run);run=[]
                run.append(span)
            if run:runs.append(run)
        # JRA justifies very short names across the name field ("ニ    コ",
        # "ゼ  ル  ダ"), so their glyph gaps exceed the normal run limit. Admit
        # such a run only when every glyph is a single kana of the same size on
        # the same baseline and the pitch between glyphs is uniform.
        for baseline_spans in (groups if len(expected)<=4 else []):
            glyphs=sorted([s for s in baseline_spans if len(normalize(s['text']))==1
                           and _kana_name(normalize(s['text']))],key=lambda s:s['bbox'][0])
            size0=float(glyphs[0]['size']) if glyphs else 0
            for i in range(len(glyphs)):
                for j in range(i+2,min(len(glyphs),i+len(expected))+1):
                    group=glyphs[i:j]
                    if len(group)!=len(expected):continue
                    if any(abs(float(g['size'])-size0)>.05*size0 for g in group):continue
                    pitches=[b['bbox'][0]-a['bbox'][0] for a,b in zip(group,group[1:])]
                    size=float(group[0]['size'])
                    gaps=[b['bbox'][0]-a['bbox'][2] for a,b in zip(group,group[1:])]
                    # Tight runs are already handled above; this path is only for
                    # glyphs spread wider than the ordinary run limit.
                    if not all(g>1.5*size for g in gaps) or not all(p<=7*size for p in pitches):continue
                    if max(pitches)-min(pitches)>.1*size:continue
                    lo,hi=group[0]['bbox'][0],group[-1]['bbox'][2]
                    if any(lo<s['bbox'][0]<hi and s not in group and normalize(s.get('text',''))
                           for s in baseline_spans):continue
                    runs.append(group)
        for group in runs:
            if normalize(''.join(s['text'] for s in group))!=expected:continue
            box=[min(s['bbox'][0] for s in group),min(s['bbox'][1] for s in group),
                 max(s['bbox'][2] for s in group),max(s['bbox'][3] for s in group)]
            size=float(group[0]['size'])
            numbers=[s for s in spans if normalize(s.get('text','')).isdigit()
                     and .7*size<=float(s.get('size',0))<=1.25*size
                     and 0<=box[0]-s['bbox'][2]<=3*size
                     and min(box[3],s['bbox'][3])>max(box[1],s['bbox'][1])]
            if len(numbers)!=1 or normalize(numbers[0]['text'])!=str(horse_no):continue
            hits.append({'horse_no':horse_no,'name':expected,'name_bbox':box,
                         'printed_number':normalize(numbers[0]['text']),
                         'number_bbox':list(numbers[0]['bbox']),
                         'proof':'EXACT_SAME_BLOCK_BASELINE_NAME_AND_PRINTED_NUMBER'})
    return hits[0] if len(hits)==1 else None


def reconcile_pdf_column_with_detail(
    artifact:Dict[str,Any], race_no:int, detail_active:Dict[str,Any]
)->Tuple[Dict[str,Any],Dict[str,Any]]:
    try:
        return _reconcile_pdf_column(artifact,race_no,detail_active,printed_table=False)
    except ValueError as original:
        if not str(original).startswith(('JRA_OFFICIAL_PDF_TARGET_COLUMN_',
                                          'JRA_OFFICIAL_PDF_DETAIL_NAME_PROOF_FAIL:')):
            raise
        try:
            return _reconcile_pdf_column(artifact,race_no,detail_active,printed_table=True)
        except ValueError:
            raise original from None


def _runner_marker_count(text:str, printed_table:bool)->int:
    """Count runner nationality markers ("Ballade（JPN）") in one race column.

    Sire/dam origin notes in the pedigree block are printed right after a kanji
    country name ("仏（FR）", "伯刺（BRZ）", "英（GB）"); they are not runners and
    must not inflate the runner count proof.
    """
    # FR and GB are two-letter nationalities printed on the official card, not
    # the adjacent English race metadata. Keep the legacy proof unchanged.
    country=r'(?:[A-Z]{3}|FR|GB)' if printed_table else r'[A-Z]{3}'
    return len(re.findall(r'(?<![一-龯々])[（(]'+country+r'[）)]',str(text or '')))


def _reconcile_pdf_column(artifact, race_no, detail_active, *, printed_table):
    """Rebuild the official PDF runner universe after strict PDF/detail proof.

    Live JRA meeting PDFs use dense multi-column layouts.  PyMuPDF text-block
    ordering can cause the legacy marker parser to bind the right race header
    to a later column's runners.  This recovery path does not relax source
    authority: it requires the target R<n> column to exist in the official PDF,
    requires exactly one nationality marker per official-detail runner, and
    requires every official-detail horse name to be visibly recoverable from
    that same PDF column before using the detail table only for row numbering
    and current identity fields.
    """
    snap=next(
        (s for s in (artifact.get("sources") or [])
         if isinstance(s,dict) and s.get("source_id")=="JRA-OFFICIAL-RACE-PDF"),
        None
    )
    if not snap or not snap.get("raw_gzip_b64"):
        raise ValueError("JRA_OFFICIAL_PDF_RAW_SNAPSHOT_REQUIRED_FOR_RECONCILIATION")
    raw=gzip.decompress(base64.b64decode(str(snap["raw_gzip_b64"])))
    if hashlib.sha256(raw).hexdigest()!=snap.get('raw_sha256'):
        raise ValueError('JRA_OFFICIAL_PDF_RAW_HASH_MISMATCH')
    doc=fitz.open(stream=raw,filetype="pdf")
    target_text=None; page_no=None; clip_coords=None
    try:
        for i,page in enumerate(doc):
            clip=(_column_clip_for_race(page,int(race_no),printed_table=True) if printed_table
                  else _column_clip_for_race(page,int(race_no)))
            if clip is None:
                continue
            target_text=page.get_text("text",clip=clip,sort=True)
            target_blocks=page.get_text("dict",clip=clip)['blocks']
            page_no=i+1
            clip_coords=[round(float(clip.x0),3),round(float(clip.y0),3),
                         round(float(clip.x1),3),round(float(clip.y1),3)]
            break
    finally:
        doc.close()
    if not target_text:
        raise ValueError("JRA_OFFICIAL_PDF_TARGET_COLUMN_NOT_FOUND_FOR_RECONCILIATION")

    detail_runners=list(detail_active.get("runners") or [])
    if not detail_runners:
        raise ValueError("JRA_DETAIL_ACTIVE_RUNNERS_REQUIRED_FOR_PDF_RECONCILIATION")
    marker_count=_runner_marker_count(target_text,printed_table)
    if marker_count!=len(detail_runners):
        raise ValueError(
            f"JRA_OFFICIAL_PDF_TARGET_COLUMN_RUNNER_COUNT_PROOF_FAIL:{marker_count}!={len(detail_runners)}"
        )

    lines=target_text.splitlines()
    normalized_names=[re.sub(r'\s+','',unicodedata.normalize('NFKC',str(r.get('canonical_name') or r.get('name') or ''))) for r in detail_runners]
    unique_names=len(set(normalized_names))==len(normalized_names)
    if printed_table and not unique_names:
        raise ValueError('JRA_OFFICIAL_PDF_DETAIL_NAME_PROOF_FAIL:DUPLICATE_IDENTITY')
    missing=[]
    proofs=[]
    geometry_proofs=[]
    for r in detail_runners:
        name=re.sub(r"\s+","",str(r.get("canonical_name") or r.get("name") or ""))
        if not name:
            missing.append({"horse_no":r.get("horse_no"),"name":name,"reason":"EMPTY_NAME"})
            continue
        # PDF layout may split a horse name with ownership/trainer metadata
        # (e.g. オ|ミゴト, ゴ|ンタ, ビ|ゾ|ー).  Require the ordered Katakana
        # character sequence on one target-column line while allowing only
        # non-Katakana material between name characters.
        pat="[^ァ-ヶー]{0,400}".join(re.escape(ch) for ch in name)
        hits=[ln for ln in lines if re.search(pat,ln)]
        if printed_table and len(hits)>1:
            missing.append({'horse_no':r.get('horse_no'),'name':name,'reason':'PDF_NAME_AMBIGUOUS'})
        elif printed_table or not hits:
            # A recovered boundary must independently establish every
            # printed horse number and name before matching to DETAIL.
            proof=_split_name_geometry_proof(target_blocks,r.get('horse_no'),name)
            if proof is None or not unique_names:
                reason='PDF_NAME_NUMBER_NOT_BOUND' if printed_table else 'PDF_NAME_NOT_FOUND'
                missing.append({'horse_no':r.get('horse_no'),'name':name,'reason':reason})
            else:
                geometry_proofs.append(proof)
                proofs.append({'horse_no':int(r['horse_no']),'name':name})
        else:
            proofs.append({"horse_no":int(r.get("horse_no")),"name":name})

    if missing:
        raise ValueError(
            "JRA_OFFICIAL_PDF_DETAIL_NAME_PROOF_FAIL:"
            +json.dumps(missing,ensure_ascii=False,separators=(",",":"))
        )

    pdf_u=artifact.get("jra_official_pdf_runner_universe") or {}
    runners=[]
    for x in detail_runners:
        y=dict(x)
        y["source"]="JRA_OFFICIAL_RACE_PDF_RECONCILED_WITH_JRADB_DETAIL"
        y["pdf_name_presence_verified"]=True
        runners.append(y)
    out={
        "profile":PROFILE,
        "source_id":"JRA-OFFICIAL-RACE-PDF",
        "source_snapshot_sha256":snap.get("snapshot_sha256"),
        "raw_sha256":snap.get("raw_sha256"),
        "official_pdf_url":snap.get("final_url"),
        "pdf_page_number":page_no,
        "pdf_column_clip":clip_coords,
        "race_no":int(race_no),
        "declared_runner_count":len(runners),
        "runner_count":len(runners),
        "runners":runners,
        "universe_type":"ACTIVE",
        "detail_assisted_row_mapping":True,
        "independent_pdf_name_presence_verified":True,
        "pdf_target_column_nationality_marker_count":marker_count,
        "pdf_name_presence_proofs":proofs,
        "reconciliation_policy":"STRICT_PDF_TARGET_COLUMN_PRESENCE_PLUS_JRA_DETAIL_ROW_MAPPING",
    }
    out["runner_universe_sha256"]=sha_obj(out)
    diag={
        "status":"PASS / STRICT PDF TARGET-COLUMN PRESENCE PROOF",
        "race_no":int(race_no),
        "pdf_page_number":page_no,
        "pdf_column_clip":clip_coords,
        "runner_count":len(runners),
        "nationality_marker_count":marker_count,
        "all_detail_names_verified_in_target_pdf_column":True,
        "production_authority":"JRA_OFFICIAL_PDF",
        "detail_role":"ROW_MAPPING_ONLY_AFTER_PDF_PRESENCE_PROOF",
    }
    if printed_table:
        out['pdf_column_boundary_proof']='ALIGNED_PRINTED_PEER_RUNNER_TABLES'
        diag['pdf_column_boundary_proof']=out['pdf_column_boundary_proof']
    if geometry_proofs:
        out['pdf_split_name_geometry_proofs']=geometry_proofs
        diag['pdf_split_name_geometry_proofs']=geometry_proofs
    if printed_table or geometry_proofs:
        out['runner_universe_sha256']=sha_obj({k:v for k,v in out.items() if k!='runner_universe_sha256'})
    diag["sha256"]=sha_obj(diag)
    return out,diag


def apply_official_detail_status(artifact, declared, active):
    """PDF proves every listed identity; fresh official detail owns scratches."""
    pdf=artifact['jra_official_runner_universe']
    def identities(rows):
        out={}
        for row in rows:
            no=int(row['horse_no'])
            if no in out:raise ValueError('JRA_DECLARED_RUNNER_DUPLICATED')
            out[no]=re.sub(r'\s+','',str(row.get('name') or ''))
        return out
    if identities(pdf['runners'])!=identities(declared['runners']):
        raise ValueError('JRA_DECLARED_PDF_DETAIL_IDENTITY_MISMATCH')
    statuses={int(r['horse_no']):r.get('status') for r in declared['runners']}
    if any(v not in {'ACTIVE','CANCELLED','EXCLUDED'} for v in statuses.values()):
        raise ValueError('JRA_OFFICIAL_RUNNER_STATUS_UNKNOWN')
    expected={n for n,s in statuses.items() if s=='ACTIVE'}
    if identities(active['runners'])!={n:name for n,name in identities(declared['runners']).items() if n in expected}:
        raise ValueError('JRA_DETAIL_ACTIVE_DECLARED_STATUS_MISMATCH')
    detail_rows={int(r['horse_no']):r for r in declared['runners']}
    rows=[]; completed=[]; conflicts=[]
    for r in pdf['runners']:
        no=int(r['horse_no'])
        row={**r,'status':statuses[no],
             'status_source_id':declared['source_id'],
             'status_source_snapshot_sha256':declared.get('source_snapshot_sha256')}
        # The identity sets were reconciled above. The same official detail
        # page can therefore retain a printed fact that the PDF text parser
        # missed. Existing PDF values remain immutable; disagreements are
        # diagnostic and do not create a new admission condition.
        for field in ('assigned_weight','frame_no'):
            previous=row.get(field); observed=detail_rows[no].get(field)
            if observed is None:
                continue
            if previous is None:
                row[field]=observed
                provenance={'source_id':declared['source_id'],
                            'source_snapshot_sha256':declared.get('source_snapshot_sha256')}
                row['detail_fact_sources']={**(row.get('detail_fact_sources') or {}),field:provenance}
                completed.append({'horse_no':no,'field':field,'value':observed,**provenance})
            elif previous!=observed:
                conflicts.append({'horse_no':no,'field':field,
                                  'pdf_value':previous,'detail_value':observed})
        rows.append(row)
    if completed or conflicts:
        reconciliation=artifact.setdefault('official_runner_universe_reconciliation',{})
        if completed:reconciliation['completed_detail_facts']=completed
        if conflicts:reconciliation['detail_fact_conflicts']=conflicts
    listed={**pdf,'universe_type':'DECLARED','runners':rows,'runner_count':len(rows)}
    listed['runner_universe_sha256']=sha_obj({k:v for k,v in listed.items() if k!='runner_universe_sha256'})
    selected=[r for r in rows if r['status']=='ACTIVE']
    live={**listed,'universe_type':'ACTIVE','runners':selected,'runner_count':len(selected),
          'declared_runner_count':len(rows)}
    live['runner_universe_sha256']=sha_obj({k:v for k,v in live.items() if k!='runner_universe_sha256'})
    artifact['jra_declared_runner_universe']=listed
    artifact['jra_official_runner_universe']=live
    artifact['jra_official_runner_universe_sha256']=sha_obj(live)
    artifact['official_runner_universe']=live
    artifact['official_runner_universe_sha256']=live['runner_universe_sha256']
    return artifact


def fetch_and_enrich_official_pdf(
    artifact:Dict[str,Any], prediction_cutoff:str, *,
    race_date:str, venue_id:str, race_no:int, meeting_key:str
)->Dict[str,Any]:
    url=official_pdf_url(race_date,venue_id,meeting_key)
    validate_public_url(url)
    spec={
        "source_id":"JRA-OFFICIAL-RACE-PDF",
        "source_class":"OFFICIAL_JRA_RACE_CARD_PDF",
        "authority":"JRA_OFFICIAL",
        "priority":130,
        "official":True,
        "required":True,
        "url":url,
        "max_bytes":6500000,
        "timeout_seconds":30,
        "extract":[],
    }
    opener=urllib.request.build_opener(_SafeRedirect())
    req=urllib.request.Request(url,headers={
        "User-Agent":"KeibaMetrics-JRA-Source-Acquisition/1.2",
        "Accept":"application/pdf,*/*;q=0.1",
        "Accept-Language":"ja,en;q=0.5",
    })
    fetched_at=utcnow()
    # Owner 2026-12-07 decision 11: one delayed retry per run for an official 403.
    with _access_retry.call_with_403_retry(lambda:opener.open(req,timeout=30),url=url,
                                           prediction_cutoff=prediction_cutoff) as resp:
        final_url=resp.geturl(); validate_public_url(final_url)
        raw=resp.read(6500001)
        if len(raw)>6500000:
            raise ValueError("JRA_OFFICIAL_PDF_MAX_BYTES_EXCEEDED")
        if not raw.startswith(b"%PDF"):
            raise ValueError("JRA_OFFICIAL_PDF_MAGIC_INVALID")
        headers={k.lower():v for k,v in resp.headers.items()}
        snapshot,serr=snapshot_from_bytes(
            spec,raw,final_url=final_url,status_code=int(getattr(resp,"status",200)),
            headers=headers,fetched_at=fetched_at,prediction_cutoff=prediction_cutoff
        )
        if snapshot.get("cutoff_relation")=="POST_CUTOFF":
            raise ValueError("JRA_OFFICIAL_PDF_POST_CUTOFF")
        if serr:
            raise ValueError("JRA_OFFICIAL_PDF_SNAPSHOT_ERROR:"+"|".join(serr))
    # Preserve the actually fetched official Raw even if both legacy parsers
    # fail. Keeping evidence does not admit a runner universe or a SOURCE PASS.
    artifact["sources"]=list(artifact.get("sources") or [])+[snapshot]
    page_fallback_requires_detail=False
    with fitz.open(stream=raw,filetype="pdf") as doc:
        try:
            universe=parse_runner_universe_from_doc(doc,int(race_no))
        except Exception:
            pages=[p.get_text("text") for p in doc]
            universe=parse_runner_universe_from_pages(pages,int(race_no))
            page=doc[universe["pdf_page_number"]-1]
            page_fallback_requires_detail=any(
                _race_label_number(word[4]) not in (None,int(race_no))
                for word in page.get_text("words")
            )
    universe["source_snapshot_sha256"]=snapshot["snapshot_sha256"]
    universe["raw_sha256"]=snapshot["raw_sha256"]
    universe["official_pdf_url"]=final_url
    if page_fallback_requires_detail:
        universe["pdf_multi_race_page_fallback"]=True
    universe["runner_universe_sha256"]=sha_obj({k:v for k,v in universe.items() if k!="runner_universe_sha256"})
    artifact["jra_official_pdf_runner_universe"]=universe
    artifact["jra_official_pdf_runner_universe_sha256"]=sha_obj(universe)
    if page_fallback_requires_detail:
        artifact.setdefault("warnings",[]).append("JRA_OFFICIAL_PDF_MULTI_RACE_PAGE_FALLBACK_REQUIRES_DETAIL")
        return artifact
    artifact["jra_declared_runner_universe"]={**universe,"universe_type":"DECLARED"}
    artifact["jra_official_runner_universe"]=universe
    artifact["jra_official_runner_universe_sha256"]=sha_obj(universe)
    artifact["official_runner_universe"]=universe
    artifact["official_runner_universe_sha256"]=universe["runner_universe_sha256"]
    return artifact
