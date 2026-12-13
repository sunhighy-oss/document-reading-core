import argparse,json
from pathlib import Path
from .reading import ReadingLibrary

def main():
 p=argparse.ArgumentParser(description='文档提取和进度核心；不自动播放语音')
 p.add_argument('--data',default='data');s=p.add_subparsers(dest='action',required=True)
 x=s.add_parser('import');x.add_argument('file')
 s.add_parser('list')
 x=s.add_parser('page');x.add_argument('id');x.add_argument('--start',type=int,default=0);x.add_argument('--limit',type=int,default=20)
 x=s.add_parser('progress');x.add_argument('id');x.add_argument('position',type=int);x.add_argument('--offset',type=int,default=0);x.add_argument('--style',choices=['normal','lively','deep','story'],default='normal')
 a=p.parse_args();data=Path(a.data);data.mkdir(parents=True,exist_ok=True);lib=ReadingLibrary(data)
 if a.action=='import':file=Path(a.file);result=lib.import_file(file,file.name)
 elif a.action=='list':result=lib.books()
 elif a.action=='page':result=lib.page(a.id,a.start,a.limit)
 else:result=lib.progress(a.id,a.position,a.offset,a.style)
 print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
