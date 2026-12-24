#!/usr/bin/env python3
"""ep043 v1 captions.json + SRT from script lines (numbers as digits);
sh060 line only in QuestionHold box from first word of final line
through freeze."""
import json, pathlib, shutil
EP = pathlib.Path("/home/hatch/workspace/gen-videos-for-affiliate-git/05_episodes/ep043-giay-vay-cong-chung")
WORK = EP / "edit" / "build-v1"
TRIM_IN = {"sh010":0.70,"sh020":1.90,"sh030":0.60,"sh040":0.40,"sh050":0.00,"sh060":0.40}
LINE_START = {"sh010":0.90,"sh020":2.30,"sh030":1.30,"sh040":0.70,"sh050":0.00,"sh060":0.70}
LINE_END = {"sh010":5.00,"sh020":6.70,"sh030":6.40,"sh040":4.90,"sh050":6.40,"sh060":6.00}
LINES = {
 "sh010":"Họp họ hàng cả buổi, hoá ra chỉ chờ tôi đóng 200 triệu.",
 "sh020":"Năm ngoái chú vay mẹ tôi 50 triệu, đến nay chưa thấy một đồng.",
 "sh030":"Tôi đoán trước cả, đồng ý luôn rồi trải tờ giấy gập tư lên bàn.",
 "sh040":"Giấy vay 200 triệu, lãi 3 phần trăm, mai ra công chứng ký.",
 "sh050":"Chú kêu máu mủ, tôi trấn: trễ một năm, đất ông để lại làm tin thuộc về tôi.",
}
SRT_LINES = {
 "sh010":("Họp họ hàng cả buổi,","hoá ra chỉ chờ tôi đóng 200 triệu."),
 "sh020":("Năm ngoái chú vay mẹ tôi 50 triệu,","đến nay chưa thấy một đồng."),
 "sh030":("Tôi đoán trước cả, đồng ý luôn","rồi trải tờ giấy gập tư lên bàn."),
 "sh040":("Giấy vay 200 triệu, lãi 3 phần trăm,","mai ra công chứng ký."),
 "sh050":("Chú kêu máu mủ, tôi trấn: trễ một năm,","đất ông để lại làm tin thuộc về tôi."),
 "question":("Người nhà xin tiền — cho không giữ tình,","hay công chứng giữ cả đất lẫn tình?"),
}
def spread(line,start,end):
    words=line.split(); step=(end-start)/len(words)
    return [(w,round(start+i*step,2)) for i,w in enumerate(words)]
report=json.loads((WORK/"build-report-v1.json").read_text())
offsets={k:float(v) for k,v in report["offsets"].items()}
TOTAL=report["total_s"]; FRAMES=report["frames"]
captions,srt_cues=[],[]
for shot in LINES:
    off=offsets[shot]
    start_ms=round((off+LINE_START[shot]-TRIM_IN[shot])*1000)
    end_ms=round((off+LINE_END[shot]-TRIM_IN[shot])*1000)
    words=spread(LINES[shot],LINE_START[shot],LINE_END[shot])
    for i,(text,t) in enumerate(words):
        s=round((off+t-TRIM_IN[shot])*1000)
        e=round((off+words[i+1][1]-TRIM_IN[shot])*1000) if i+1<len(words) else end_ms
        captions.append({"text":text,"startMs":s,"endMs":min(e,s+700),"timestampMs":s,"confidence":0.0})
    srt_cues.append((shot,start_ms,end_ms,SRT_LINES[shot]))
box_start_s=offsets["sh060"]+LINE_START["sh060"]-TRIM_IN["sh060"]
box_from=round(box_start_s*30)
srt_cues.append(("question",round(box_start_s*1000),round(TOTAL*1000),SRT_LINES["question"]))
(WORK/"captions.json").write_text(json.dumps(captions,indent=1,ensure_ascii=False),encoding="utf-8")
pub=EP/"edit"/"remotion"/"public"; pub.mkdir(parents=True,exist_ok=True)
shutil.copyfile(WORK/"captions.json",pub/"captions.json")
shutil.copyfile(EP/"edit"/"master-v1-nocap.mp4",pub/"video.mp4")
(pub/"meta.json").write_text(json.dumps({"width":1080,"height":1920,"fps":30,"duration":round(FRAMES/30,4),"src":"video.mp4"}))
def ts(ms):
    ms=int(round(ms)); h,ms=divmod(ms,3600000); m,ms=divmod(ms,60000); s,ms=divmod(ms,1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"
out,prev=[],0
for i,(shot,s,e,lines) in enumerate(srt_cues,1):
    s2=max(prev,s-50); e2=min(round(TOTAL*1000),e+100)
    out.append(f"{i}\n{ts(s2)} --> {ts(e2)}\n"+"\n".join(lines)+"\n"); prev=e2
srt=EP/"delivery"/"ep043-master-v1.srt"; srt.parent.mkdir(parents=True,exist_ok=True)
srt.write_text("\n".join(out),encoding="utf-8")
print(f"captions {len(captions)} words, SRT {srt}")
print(f"QUESTION_BOX from frame {box_from} ({box_start_s:.2f}s) duration {FRAMES-box_from}, total {FRAMES}")
