import argparse, base64, contextlib, html, mimetypes, os, posixpath, re, shutil, subprocess, sys, uuid, zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

NS = {'p':'http://schemas.openxmlformats.org/presentationml/2006/main', 'a':'http://schemas.openxmlformats.org/drawingml/2006/main', 'r':'http://schemas.openxmlformats.org/officeDocument/2006/relationships', 'pr':'http://schemas.openxmlformats.org/package/2006/relationships'}
R = '{'+NS['r']+'}'
H = html.escape

@contextlib.contextmanager
def workdir(output):
    path=Path(output).resolve().parent / ('.pptx-video-'+uuid.uuid4().hex)
    path.mkdir()
    try: yield str(path)
    finally: shutil.rmtree(path)

def rels(z, part):
    folder, name = posixpath.split(part)
    path = posixpath.join(folder, '_rels', name+'.rels')
    if path not in z.namelist(): return {}
    root = ET.fromstring(z.read(path))
    return {e.get('Id'): (posixpath.normpath(posixpath.join(folder, e.get('Target').lstrip('/'))) if not e.get('Target','').startswith('/') else e.get('Target').lstrip('/'), e.get('TargetMode') == 'External', e.get('Type','')) for e in root}

def inline(p):
    parts=[]
    for node in p:
        kind=node.tag.split('}')[-1]
        if kind == 'br': parts.append('<br>'); continue
        if kind not in ('r','fld'): continue
        text=H(''.join(node.itertext())) if kind == 'fld' else H(node.findtext('a:t',default='',namespaces=NS))
        props=node.find('a:rPr',NS)
        if props is not None:
            if props.get('u') not in (None,'none'): text='<u>'+text+'</u>'
            if props.get('i') == '1': text='<em>'+text+'</em>'
            if props.get('b') == '1': text='<strong>'+text+'</strong>'
            color=props.find('./a:solidFill/a:srgbClr',NS)
            if color is not None and re.fullmatch(r'[0-9a-fA-F]{6}',color.get('val','')):
                text='<span style="color:#'+color.get('val')+'">'+text+'</span>'
        parts.append(text)
    return ''.join(parts)

def text_shape(shape):
    paragraphs=[]
    for p in shape.findall('./p:txBody/a:p',NS):
        content=inline(p)
        if not re.sub('<[^>]+>','',content).strip(): continue
        prop=p.find('a:pPr',NS)
        kind=None; level=0
        if prop is not None:
            level=int(prop.get('lvl','0'))
            if prop.find('a:buChar',NS) is not None: kind='ul'
            if prop.find('a:buAutoNum',NS) is not None: kind='ol'
        paragraphs.append((kind,level,content))
    out=[]; stack=[]
    for kind,level,content in paragraphs:
        if not kind:
            while stack: out.append('</li></'+stack.pop()+'>')
            out.append('<p>'+content+'</p>'); continue
        level=min(level, len(stack))
        while len(stack)>level+1: out.append('</li></'+stack.pop()+'>')
        if len(stack)==level+1 and stack[-1]!=kind: out.append('</li></'+stack.pop()+'>')
        if len(stack)<level+1:
            out.append('<'+kind+'><li>'+content); stack.append(kind)
        else: out.append('</li><li>'+content)
    while stack: out.append('</li></'+stack.pop()+'>')
    return ''.join(out)

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('input',nargs='?'); ap.add_argument('output',nargs='?'); ap.add_argument('--file',dest='input_option'); ap.add_argument('--output',dest='output_option'); ap.add_argument('--ffmpeg',default=shutil.which('ffmpeg')); ap.add_argument('--reference'); args=ap.parse_args()
    args.input=args.input_option or args.input
    if not args.input: ap.error('Bitte --file DATEI.pptx angeben.')
    args.output=args.output_option or args.output or str(Path(args.input).with_suffix('.html'))
    if Path(args.input).resolve()==Path(args.output).resolve(): ap.error('Eingabe und Ausgabe müssen verschieden sein.')
    if not args.ffmpeg:
        candidates=sorted((Path.home()/'dev').glob('*/node_modules/ffmpeg-static/ffmpeg.exe'))
        if candidates: args.ffmpeg=str(candidates[0])
    if not args.ffmpeg: sys.exit('FFmpeg fehlt. Installieren oder --ffmpeg PFAD angeben.')
    template=(Path(__file__).resolve().parent.parent/'assets/template.html').read_text(encoding='utf-8')
    warnings=[]; slides=[]
    with zipfile.ZipFile(args.input) as z, workdir(args.output) as td:
        pres='ppt/presentation.xml'; relationships=rels(z,pres); root=ET.fromstring(z.read(pres))
        for number, sid in enumerate(root.findall('./p:sldIdLst/p:sldId',NS),1):
            rid=sid.get(R+'id'); part=relationships[rid][0]; sroot=ET.fromstring(z.read(part)); sr=rels(z,part); shapes=[]; videos=[]; title=None
            tree=sroot.find('./p:cSld/p:spTree',NS)
            for shape in tree:
                tag=shape.tag.split('}')[-1]
                if tag=='sp':
                    content=text_shape(shape); ph=shape.find('./p:nvSpPr/p:nvPr/p:ph',NS)
                    if content:
                        if ph is not None and ph.get('type') in ('title','ctrTitle') and title is None: title=re.sub(r'^<p>(.*)</p>$',r'\1',content)
                        else:
                            off=shape.find('./p:spPr/a:xfrm/a:off',NS)
                            shapes.append((int(off.get('y','0')) if off is not None else 0,int(off.get('x','0')) if off is not None else 0,content))
                elif tag=='pic':
                    media=shape.find('.//a:videoFile',NS); embedded=next((x for x in shape.iter() if x.tag.endswith('}media') and x.get(R+'embed')),None)
                    if media is None and embedded is None:
                        warnings.append(f'Folie {number}: Bild oder Grafik nicht übernommen.'); continue
                    mediaid=embedded.get(R+'embed') if embedded is not None else media.get(R+'link')
                    relation=sr.get(mediaid)
                    if not relation or relation[1] or relation[0] not in z.namelist(): raise ValueError(f'Folie {number}: Video ist nur verlinkt oder fehlt. Bitte Originalvideodatei oder PowerPoint mit eingebettetem Video bereitstellen.')
                    source=Path(td)/('source'+str(len(videos))+Path(relation[0]).suffix); source.write_bytes(z.read(relation[0])); target=Path(td)/('video'+str(len(videos))+'.mp4')
                    cmd=[str(args.ffmpeg),'-y','-loglevel','error','-i',str(source),'-map','0:v:0','-map','0:a:0?','-vf',"scale='min(1280,iw)':-2",'-c:v','libx264','-preset','veryfast','-crf','23','-pix_fmt','yuv420p','-c:a','aac','-movflags','+faststart',str(target)]
                    subprocess.run(cmd,check=True)
                    image=shape.find('./p:blipFill/a:blip',NS); poster=None
                    if image is not None and image.get(R+'embed') in sr:
                        ref=sr[image.get(R+'embed')]
                        if not ref[1] and ref[0] in z.namelist(): poster=(z.read(ref[0]),mimetypes.guess_type(ref[0])[0] or 'image/png')
                    if not poster:
                        frame=Path(td)/'poster.jpg'; result=subprocess.run([str(args.ffmpeg),'-y','-loglevel','error','-i',str(target),'-frames:v','1',str(frame)],capture_output=True)
                        if result.returncode==0 and frame.exists(): poster=(frame.read_bytes(),'image/jpeg')
                        else: warnings.append(f'Folie {number}: Kein Vorschaubild verfügbar oder erzeugbar.')
                    videos.append((target.read_bytes(),poster))
                elif tag in ('graphicFrame','grpSp','cxnSp','contentPart'):
                    warnings.append(f'Folie {number}: PowerPoint-Element {tag} (z. B. Diagramm, Tabelle oder Gruppe) nicht übernommen.')
            slides.append((title,sorted(shapes),videos))
    reference_title=None
    if args.reference:
        with open(args.reference,encoding='utf-8') as f:
            match=re.search(r'<title[^>]*>(.*?)</title>',f.read(20000),re.I|re.S)
            if match: reference_title=html.unescape(re.sub('<[^>]+>','',match.group(1))).strip()
    shared=None
    if len(slides)>1 and slides[0][0] and not slides[0][1] and not slides[0][2]: shared=slides.pop(0)[0]
    page_title=shared or (slides[0][0] if slides else None) or (H(reference_title) if reference_title else None)
    document_title=page_title or H(Path(args.input).stem)
    content=['<h1>'+page_title+'</h1>'] if page_title else []
    for index,(title,shapes,videos) in enumerate(slides):
        if title and title!=page_title: content.append('<h2>'+title+'</h2>')
        elif len(slides)>1 and not title: content.append(f'<h2>Folie {index+1}</h2>')
        content.append('<div class="content"><section class="tasks">'+''.join(x[2] for x in shapes)+'</section><div>')
        for data,poster in videos:
            poster_attr=' poster="data:'+poster[1]+';base64,'+base64.b64encode(poster[0]).decode()+'"' if poster else ''
            encoded=base64.b64encode(data).decode()
            content.append('<section class="player" aria-label="Video"><div class="frame"><video playsinline preload="metadata"'+poster_attr+'></video><button type="button" class="video-tap" aria-label="Video abspielen"><span aria-hidden="true">▶</span></button></div><div class="bar"><button class="toggle" type="button">Abspielen</button><input class="timeline" type="range" min="0" max="0" value="0" step="0.01" disabled aria-label="Videoposition"><span class="time">0:00 / 0:00</span></div><p class="error" hidden>Das Video konnte nicht abgespielt werden. Öffne die Seite in Safari und lade sie erneut.</p><script type="application/octet-stream">'+encoded+'</script></section>')
        content.append('</div></div>')
    if not any(s[2] for s in slides): warnings.append('Kein eingebettetes Video gefunden.')
    output=template.replace('@@TITLE@@',re.sub('<[^>]+>','',document_title)).replace('@@CONTENT@@',''.join(content))
    Path(args.output).write_text(output,encoding='utf-8')
    print(f'Erstellt: {args.output}; Folien: {len(slides)}; Videos: {sum(len(s[2]) for s in slides)}')
    for warning in warnings: print('WARNUNG: '+warning)

if __name__=='__main__':
    try: main()
    except (ValueError, KeyError, zipfile.BadZipFile, subprocess.CalledProcessError) as e: sys.exit(str(e))
