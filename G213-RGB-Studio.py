#!/usr/bin/env python3
import tkinter as tk
from tkinter import ttk,colorchooser,filedialog,messagebox
import math,colorsys,random,time,subprocess,shutil,threading,queue,json,pathlib
EXE=shutil.which('g213-led')
MODES=['Einfarbig','5 Zonen','Aus','Rainbow Flow','Knight Rider','Fire','Ocean','Aurora','Police','Gewitter','Nuclear','Sunset','Heartbeat','Casino','Ice','Cyberpunk','Lava','Komet','Scanner','Atmen','CPU-Auslastung','CPU-Temperatur','Eigene Welle']
root=tk.Tk();root.title('G213 RGB Studio 2.2.1');root.geometry('780x620');root.configure(bg='#151923')
style=ttk.Style();style.theme_use('clam');style.configure('.',background='#151923',foreground='#e5e9f2',fieldbackground='#293142');style.configure('TButton',background='#303b52');style.map('TCombobox',fieldbackground=[('readonly','#293142')],foreground=[('readonly','#ffffff')]);style.configure('TLabel',background='#151923')
mode=tk.StringVar(value='Rainbow Flow');color=tk.StringVar(value='#8000ff');speed=tk.DoubleVar(value=1);brightness=tk.DoubleVar(value=85);zones=['#ff0000','#ff8000','#00ff00','#0088ff','#8000ff'];status=tk.StringVar(value='Bereit');running=False;start=0;last=None;frames=queue.Queue(maxsize=1);results=queue.Queue();generation=0;closed=False

def rgb(s):return tuple(int(s[i:i+2],16) for i in (1,3,5))
def hsv(h,s=1,v=1):return tuple(int(x*255) for x in colorsys.hsv_to_rgb(h%1,s,max(0,min(1,v))))
def mix(a,b,x):return tuple(int(u*(1-x)+v*x) for u,v in zip(a,b))
def scale(a,x):return tuple(int(v*max(0,min(1,x))) for v in a)
def hx(a):return ''.join(f'{v:02x}' for v in a)
def worker():
    while True:
        item=frames.get()
        if item is None:return
        gen,cols=item
        try:
            if not EXE:raise RuntimeError('g213-led fehlt. Installiere g810-led.')
            commands=[['-a',cols[0]]] if len(set(cols))==1 else [['-r',str(i+1),c] for i,c in enumerate(cols)]
            for args in commands:
                if gen!=generation:return_to_loop=True;break
                p=subprocess.run([EXE]+args,capture_output=True,text=True,timeout=4)
                if p.returncode:raise RuntimeError((p.stderr+p.stdout).strip() or 'Zugriff fehlgeschlagen. Berechtigungen prüfen.')
            else:results.put((gen,None))
        except Exception as e:results.put((gen,str(e)))
threading.Thread(target=worker,daemon=True).start()
def send(cols):
    try:frames.get_nowait()
    except queue.Empty:pass
    frames.put_nowait((generation,cols))
prev_cpu=None
def cpu():
    global prev_cpu
    a=list(map(int,pathlib.Path('/proc/stat').read_text().splitlines()[0].split()[1:8]));cur=(sum(a),a[3]+a[4]);old=prev_cpu;prev_cpu=cur
    return 0 if not old or cur[0]==old[0] else max(0,min(1,1-(cur[1]-old[1])/(cur[0]-old[0])))
def temp():
    vals=[]
    for p in pathlib.Path('/sys/class/hwmon').glob('hwmon*'):
        try:
            if (p/'name').read_text().strip() not in ('coretemp','k10temp','zenpower','cpu_thermal'):continue
            vals.extend(float(f.read_text())/1000 for f in p.glob('temp*_input'))
        except (OSError,ValueError):pass
    if not vals:raise RuntimeError('Kein unterstützter CPU-Temperatursensor gefunden.')
    return max(vals)
def effect(t):
    m=mode.get();base=rgb(color.get());w=lambda x:(1+math.sin(x))/2
    if m=='Einfarbig':return [base]*5
    if m=='5 Zonen':return list(map(rgb,zones))
    if m=='Aus':return [(0,0,0)]*5
    if m=='CPU-Auslastung':
        v=cpu()*5;return [scale(hsv(.33-i*.075),max(.04,min(1,v-i))) for i in range(5)]
    if m=='CPU-Temperatur':return [hsv(.66*(1-max(0,min(1,(temp()-30)/60))))]*5
    out=[]
    for i in range(5):
        x=i/4;z=t-x*2
        if m=='Rainbow Flow':c=hsv(t*.13+x*.65)
        elif m in ('Knight Rider','Scanner','Komet'):
            pos=4*(1-abs((t*.8)%2-1));c=scale((255,0,0) if m=='Knight Rider' else base,math.exp(-abs(i-pos)*(1.3 if m=='Komet' else 2.3)))
        elif m=='Fire':c=hsv(random.uniform(.015,.13),1,random.uniform(.3,1))
        elif m=='Ocean':c=hsv(.49+.12*w(z*2),.9,.25+.75*w(z*2))
        elif m=='Aurora':c=hsv(.30+.48*w(z),.85,.35+.65*w(z*1.3))
        elif m=='Police':c=scale((255,0,0) if i<2 else (0,40,255),1 if (int(t*2)%2==0)==(i<2) else .03)
        elif m=='Gewitter':c=(220,235,255) if random.random()<.06 else (2,5,45)
        elif m=='Nuclear':c=scale((100,255,0),.08+.92*w(z*2))
        elif m=='Sunset':c=mix((255,65,0),(155,0,190),w(z))
        elif m=='Heartbeat':c=scale(base,max(.04,math.exp(-((t%2-.2)/.09)**2),.7*math.exp(-((t%2-.48)/.12)**2)))
        elif m=='Casino':c=hsv(random.Random(int(t*3)*10+i).random())
        elif m=='Ice':c=mix((0,60,170),(200,250,255),random.random()**3)
        elif m=='Cyberpunk':c=mix((255,0,150),(0,255,220),w(z*2))
        elif m=='Lava':c=mix((80,0,0),(255,95,0),w(z*1.3))
        elif m=='Atmen':c=scale(base,.03+.97*w(t*2))
        else:c=mix(rgb(zones[i]),rgb(zones[(i+1)%5]),w(z*2))
        out.append(c)
    return out

def tick():
    global running,last,generation
    while not results.empty():
        g,e=results.get()
        if g==generation:
            if e:running=False;generation+=1;status.set('Fehler: '+e)
            else:status.set('Tastatur aktualisiert')
    if running:
        try:
            cols=[hx(scale(c,brightness.get()/100)) for c in effect((time.monotonic()-start)*speed.get())]
            for i,c in enumerate(cols):canvas.itemconfigure(rects[i],fill='#'+c)
            if cols!=last:send(cols);last=cols
        except Exception as e:running=False;status.set(str(e))
    root.after(160,tick)
def apply():
    global running,start,last,generation
    generation+=1;running=True;start=time.monotonic();last=None;status.set('Aktiv')
def stop():
    global running,generation
    running=False;generation+=1;status.set('Animation gestoppt – letzte Farbe bleibt')
def off():mode.set('Aus');apply()
def pick(i=None):
    c=colorchooser.askcolor(color.get() if i is None else zones[i])[1]
    if c:
        if i is None:color.set(c);swatch.configure(bg=c)
        else:zones[i]=c;mode.set('5 Zonen')
        apply()
def save():
    p=filedialog.asksaveasfilename(defaultextension='.json');
    if p:pathlib.Path(p).write_text(json.dumps(dict(mode=mode.get(),color=color.get(),zones=zones,speed=speed.get(),brightness=brightness.get()),indent=2))
def load():
    p=filedialog.askopenfilename();
    if not p:return
    try:
        d=json.loads(pathlib.Path(p).read_text());assert d['mode'] in MODES and len(d['zones'])==5
        for c in [d['color']]+d['zones']:assert len(c)==7 and c.startswith('#');rgb(c)
        mode.set(d['mode']);color.set(d['color']);zones[:]=d['zones'];speed.set(float(d['speed']));brightness.set(float(d['brightness']));swatch.configure(bg=color.get());apply()
    except Exception as e:messagebox.showerror('Profil','Ungültiges Profil: '+str(e))
f=ttk.Frame(root,padding=24);f.pack(fill='both',expand=True)
ttk.Label(f,text='G213  /  RGB STUDIO 2.2.1',font=('Sans',24,'bold')).pack(anchor='w');ttk.Label(f,text='FÜNF ZONEN  •  LIVE-EFFEKTE  •  LOKALE STEUERUNG').pack(anchor='w',pady=(0,16))
canvas=tk.Canvas(f,height=155,bg='#10131b',highlightthickness=0);canvas.pack(fill='x');rects=[]
for i in range(5):
    r=canvas.create_rectangle(12+i*140,15,144+i*140,140,fill=zones[i],outline='#394052',width=2);rects.append(r);canvas.tag_bind(r,'<Button-1>',lambda e,i=i:pick(i));a=canvas.create_text(78+i*140,78,text=f'ZONE {i+1}',fill='white',font=('Sans',11,'bold'));canvas.tag_bind(a,'<Button-1>',lambda e,i=i:pick(i))
controls=ttk.Frame(f);controls.pack(fill='x',pady=16);controls.columnconfigure(1,weight=1)
ttk.Label(controls,text='Effekt').grid(row=0,column=0,sticky='w');ttk.Combobox(controls,textvariable=mode,values=MODES,state='readonly').grid(row=0,column=1,sticky='ew',padx=12)
swatch=tk.Button(controls,text='Farbe',bg=color.get(),fg='white',command=pick);swatch.grid(row=0,column=2)
for i,(label,var,a,b) in enumerate([('Tempo',speed,.15,4),('Helligkeit',brightness,0,100)],1):
    ttk.Label(controls,text=label).grid(row=i,column=0,sticky='w',pady=8);ttk.Scale(controls,variable=var,from_=a,to=b).grid(row=i,column=1,sticky='ew',padx=12)
b=ttk.Frame(f);b.pack(fill='x');
for title,fn in [('Start / Anwenden',apply),('Stopp',stop),('Aus',off),('Profil speichern',save),('Profil laden',load)]:ttk.Button(b,text=title,command=fn).pack(side='left',padx=3)
ttk.Label(f,text='Klicke auf eine Zone, um ihre Farbe zu ändern. Animationen laufen, solange das Programm offen ist.',wraplength=700).pack(anchor='w',pady=18)
ttk.Label(f,textvariable=status,wraplength=700).pack(anchor='w');root.after(160,tick)
# Keep the animation engine alive when the window is closed.
import os, signal, socket
# A private runtime directory and advisory lock prevent concurrent starts.
import fcntl
runtime = pathlib.Path(os.environ.get('XDG_RUNTIME_DIR', str(pathlib.Path.home()/'.cache'))) / 'g213-rgb-studio'
runtime.mkdir(mode=0o700, parents=True, exist_ok=True)
address = str(runtime / 'control.sock')
instance_lock = open(runtime / 'instance.lock', 'a')
try:
    fcntl.flock(instance_lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
except BlockingIOError:
    for attempt in range(20):
        try:
            with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as client:
                client.settimeout(.2)
                client.connect(address)
                if '--background' not in __import__('sys').argv:
                    client.sendall(b'show')
            break
        except OSError:
            time.sleep(.1)
    root.destroy()
    raise SystemExit(0)
pathlib.Path(address).unlink(missing_ok=True)
listener = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
listener.bind(address)
os.chmod(address, 0o600)
listener.listen(4)
listener.setblocking(False)
config = pathlib.Path(os.environ.get('XDG_CONFIG_HOME', str(pathlib.Path.home()/'.config'))) / 'g213-rgb-studio' / 'last-profile.json'
def persist():
    config.parent.mkdir(parents=True, exist_ok=True)
    tmp = config.with_suffix('.tmp')
    tmp.write_text(json.dumps(dict(mode=mode.get(),color=color.get(),zones=zones,speed=speed.get(),brightness=brightness.get(),running=running)))
    tmp.replace(config)
def hide():
    try: persist()
    except OSError as e: status.set(str(e))
    root.withdraw()
def quit_app():
    try: persist()
    except OSError: pass
    listener.close()
    pathlib.Path(address).unlink(missing_ok=True)
    root.destroy()
def poll():
    try:
        conn,_ = listener.accept()
        with conn:
            conn.settimeout(.1)
            if conn.recv(32)==b'show':
                root.deiconify()
                root.lift()
    except (BlockingIOError, TimeoutError, OSError): pass
    root.after(250,poll)
def autosave():
    try: persist()
    except OSError: pass
    root.after(5000,autosave)
root.protocol('WM_DELETE_WINDOW',hide)
ttk.Button(b,text='Beenden',command=quit_app).pack(side='left',padx=3)
try:
    d=json.loads(config.read_text())
    if d['mode'] in MODES and len(d['zones'])==5:
        for c in [d['color']]+d['zones']: rgb(c)
        mode.set(d['mode']);color.set(d['color']);zones[:]=d['zones']
        speed.set(float(d['speed']));brightness.set(float(d['brightness']))
        swatch.configure(bg=color.get())
        if d.get('running'): apply()
except (OSError,ValueError,KeyError,TypeError): pass
if '--background' in __import__('sys').argv: root.withdraw()
root.after(250,poll)
root.after(5000,autosave)
root.mainloop()