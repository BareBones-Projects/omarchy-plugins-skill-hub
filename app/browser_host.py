"""Opt-in Chromium native-messaging receiver. No web server or auto-install."""
import json,struct,sys
from urllib.parse import urlsplit
from . import core

def validate_capture(payload):
 if not isinstance(payload,dict) or payload.get('action')!='capture':raise ValueError('Unsupported message')
 title,url,text=payload.get('title'),payload.get('url'),payload.get('text')
 if not isinstance(title,str) or not title.strip() or len(title)>200:raise ValueError('Invalid page title')
 if not isinstance(url,str) or len(url)>2048 or urlsplit(url).scheme not in ('https','http') or not urlsplit(url).hostname:raise ValueError('Only HTTP(S) pages are supported')
 if not isinstance(text,str) or not text.strip() or len(text)>50000:raise ValueError('Invalid capture size')
 return title.strip(),url,text

def receive(inp,out):
 header=inp.read(4)
 if len(header)!=4:return
 length=struct.unpack('<I',header)[0]
 if length<2 or length>70000:raise ValueError('Native message exceeds limit')
 payload=json.loads(inp.read(length))
 title,url,body=validate_capture(payload)
 result={'ok':True,'id':core.add_capture(title,url,body)}
 data=json.dumps(result).encode()
 out.write(struct.pack('<I',len(data))+data);out.flush()

if __name__=='__main__':
 try:receive(sys.stdin.buffer,sys.stdout.buffer)
 except Exception as e:
  print('OmaSkills Manager capture rejected:',str(e),file=sys.stderr)
  sys.exit(2)
