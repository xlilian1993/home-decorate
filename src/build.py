import json
import math
import subprocess
from tempfile import TemporaryDirectory
from pathlib import Path
from xml.etree import ElementTree as E
source_dir = Path(__file__).resolve().parent
out = source_dir.parent / 'model'
out.mkdir(exist_ok=True)
items=[]
s=9.8/349
colors = dict(
    wall='eee9de', slab='807970', tile='c6c1ba', oak='76675e', wood='968775',
    light='c6bdb0', walnut='514740', fabric='d5cbbd', cream='f4eee4',
    sage='999887', green='68795c', leaf='99a27e', metal='424447', wet='b9b6b0',
    ceramic='f3f1e9', ink='303136', rug='857870', book='b0987c', sheet='eeeae1',
    glass='acbcbf', stone='ded9d1', line='777678', grout='b0aaa3',
    brass='b2a183', glow='ffe2a6', display='647c85', mint='b1c6b1'
)
room='楼板'
def solid(n,x,y,w,d,b,t,c,r=0,a=0,clip=False):
    if r<0: ring=[(math.cos(i*math.tau/24)*w/2,math.sin(i*math.tau/24)*d/2) for i in range(24)]
    elif r:
        r=min(r,w/2-.001,d/2-.001);ring=[]
        for i,(cx,cy) in enumerate([(w/2-r,d/2-r),(-w/2+r,d/2-r),(-w/2+r,-d/2+r),(w/2-r,-d/2+r)]):
            for j in range(5):
                ang=(i+j/4)*math.pi/2;ring.append((cx+r*math.cos(ang),cy+r*math.sin(ang)))
    else:ring=[(-w/2,-d/2),(w/2,-d/2),(w/2,d/2),(-w/2,d/2)]
    a=math.radians(a)
    pts=[[round((x-490+u*math.cos(a)-v*math.sin(a))*s,4),round((317-y+u*math.sin(a)+v*math.cos(a))*s,4)] for u,v in ring]
    items.append([room,n,pts,b,t,colors[c],int(clip)])
def rect(n,x1,y1,x2,y2,b,t,c,clip=False):solid(n,(x1+x2)/2,(y1+y2)/2,x2-x1,y2-y1,b,t,c,clip=clip)
def floor(x,y,X,Y,c):
    rect('楼板',x,y,X,Y,-.18,-.012,'slab');rect('地面',x,y,X,Y,-.012,0,c)
for spec in [(333,359,440,487,'oak'),(440,231,569,487,'tile'),(332,278,440,359,'tile'),(383,231,440,278,'tile'),(383,128,448,231,'wet'),(448,155,569,231,'stone'),(569,155,687,273,'oak'),(569,273,687,336,'wet'),(569,336,687,487,'oak'),(292,278,380,360,'line')]:floor(*spec)
# Tile joints and staggered wood boards.
for x,y,X,Y in [(335,361,438,484),(571,157,684,271),(571,338,684,484)]:
    for i,yy in enumerate(range(y+6,Y,6)):
        rect('板缝',x,yy,X,yy+.15,.001,.002,'rug')
        for xx in range(x+9+(i*19)%49,X,49):rect('拼缝',xx,yy-5.8,xx+.15,yy,.001,.002,'rug')
# Large stone tiles run continuously through the dining and living spaces.
for x in range(458,569,32):
    rect('砖缝',x,233,x+.24,481,.001,.002,'grout')
for y in range(251,481,32):
    rect('砖缝',442,y,566,y+.24,.001,.002,'grout')
H=2.8
room='墙体与洞口'
def wall(x,y,X,Y,b=0,t=H):rect('墙体',x,y,X,Y,b,t,'wall',True)
for q in [(292,278,298,361),(292,355,379,361),(371,278,379,359),(292,278,318,284),(357,278,386,284),(332,359,338,487),(332,481,355,487),(419,481,450,487),(558,481,590,487),(664,481,687,487),(680,155,687,487),(382,128,389,232),(383,128,416,134),(439,128,451,134),(445,129,451,232),(448,155,470,161),(545,155,590,161),(663,155,687,161),(566,157,573,237),(378,336,442,341),(437,373,442,485),(566,373,573,484),(567,270,684,275),(567,332,605,337),(633,332,684,337),(582,275,586,333),(450,229,480,233),(535,229,568,233),(389,195,412,198)]:wall(*q)
# Entrances, overhead lintels and light partition in ensuite.
for q in [(382,232,388,278),(437,341,442,373),(566,337,573,373),(566,237,573,270),(481,229,535,233),(605,332,633,337),(412,195,445,198),(318,278,357,284)]:wall(*q,2.1,H)
def window(x,X,y,Y,sill):
    wall(x,y,X,Y,0,sill);wall(x,y,X,Y,2.32,H)
    for z in [sill,2.27]:rect('窗框',x,y+1,X,Y-1,z,z+.05,'metal',True)
    for u in [x,(x+X)/2,X-1]:rect('竖窗梃',u,y+1,u+1,Y-1,sill,2.32,'metal',True)
for q in [(355,419,481,487,.48),(450,558,481,487,.18),(590,664,481,487,.48),(590,663,155,161,.65),(470,545,155,161,1.04),(416,439,128,134,1.55)]:window(*q)
room='电梯厅'
rect('电梯轿厢',300,285,369,353,.004,.03,'stone')
rect('电梯门槛',318,278,357,282,.01,.04,'metal')
room='玄关及餐边柜'
rect('玄关高柜',380,283,397,335,.04,2.50,'wood',True)
rect('家政柜',397,315,416,335,.04,2.50,'light',True)
# Front-loading laundry pair, visible from the entrance.
for bottom in [.13,1.05]:
    rect('洗烘机',398,313,415,315,bottom,bottom+.86,'metal',True)
    for i in range(15):
        angle = math.tau*i/15
        cx = 406.5 + 6*math.cos(angle)
        z = bottom+.42+.22*math.sin(angle)
        rect('机门边框',cx-.8,312.6,cx+.8,313,z-.033,z+.033,'glass',True)
rect('玄关挂衣柜',428,281,439,334,.04,2.48,'wood',True)
room='餐厅'
# Cabinet fronts face the table along the shared bathroom wall.
rect('餐边地柜',568,275,582,331,.04,.90,'wood')
rect('石纹台面',567,275,582,331,.90,.94,'stone')
rect('餐边柜背板',580,275,582,331,.94,2.50,'light',True)
for y in [275,293,312,329]:
    rect('展示柜立框',570,y,581,y+1.1,1.42,2.48,'walnut',True)
for z in [1.42,1.92,2.45]:
    rect('展示层板',570,275,582,331,z,z+.035,'wood',True)
    rect('柜内灯带',570,276,571,330,z-.014,z,'glow',True)
for y in [280,287,301,318]:
    solid('展示器皿',575,y,4,4,1.46,1.62,'ceramic',-1,clip=True)
def seat(x,y,a):
    solid('椅脚',x,y,11,11,.02,.43,'walnut',1,a)
    solid('餐椅座',x,y,15,15,.43,.49,'sage',3,a)
    rad=math.radians(a);solid('椅背',x-6*math.sin(rad),y-6*math.cos(rad),15,2,.48,.79,'sage',.8,a)
for x,y,a in [(487,288,44),(521,288,-44),(487,321,135),(521,321,-135)]:seat(x,y,a)
solid('桌座',504,305,12,12,0,.71,'walnut',-1)
solid('圆餐桌',504,305,39,39,.71,.76,'walnut',-1)
for x,y in [(494,295),(514,295),(494,315),(514,315)]:
    solid('餐盘',x,y,9,9,.76,.778,'cream',-1)
    solid('餐碗',x,y,5,5,.778,.82,'stone',-1)
solid('吊灯吊杆',504,305,.65,.65,2.04,2.80,'brass',clip=True)
for width,z in [(23,1.97),(27,2.02),(20,2.07)]:
    solid('餐桌吊灯',504,305,width,width,z,z+.035,'glow',-1,clip=True)
def plant(x,y,z):
    solid('陶瓶',x,y,4.2,4.2,z,z+.13,'ceramic',-1)
    for j in range(6):
        a=j*60;rad=math.radians(a);solid('绿植',x+2.2*math.cos(rad),y-2.2*math.sin(rad),6,2.7,z+.12,z+.15+(j%3)*.035,'green' if j%2 else 'leaf',-1,a)
plant(504,305,.76)
room='起居室'
rect('沙发侧几',535,373,562,380,.03,.43,'metal')
rect('侧几石面',535,373,562,380,.43,.455,'stone')
solid('台灯底盘',548,376,5,5,.46,.49,'brass',-1)
solid('灯柱',548,376,1,1,.49,.79,'metal',-1)
solid('灯罩',548,376,9,9,.79,.96,'cream',-1)
solid('沙发底座',548,419,30,77,.05,.32,'walnut',3)
solid('沙发靠背',560,419,7,78,.30,.87,'fabric',2)
for yy in [395,419,443]:solid('沙发座垫',546,yy,24,23,.32,.49,'cream',3)
for yy in [381,457]:solid('扶手',548,yy,31,5,.30,.65,'fabric',2)
for yy in [398,439]:solid('抱枕',555,yy,7,13,.49,.69,'sage',2,-8)
solid('椭圆茶几底座',502,421,14,30,.02,.36,'ink',-1)
solid('深色椭圆茶几',502,421,21,41,.36,.405,'metal',-1)
plant(502,417,.405)
rect('石材背景墙',442,376,445,477,.01,2.64,'stone',True)
rect('悬浮电视柜',444,381,453,468,.15,.37,'walnut')
for yy in [399,426,454]:
    rect('背景墙分缝',445,yy,445.2,yy+.28,.08,2.50,'grout',True)
rect('壁龛灯槽',445,386,446,464,.39,.42,'glow')
for yy in [397,409,434]:
    solid('电视柜摆件',449,yy,4,4,.37,.45,'metal',-1)
for x in [451,555,591,660]:
    room = '起居室' if x < 566 else '主卧'
    for dx in [0,1.5,3]:
        rect('垂地帘',x+dx,478,x+dx+1.5,480,.025,2.55,'fabric',True)
def bed(y,clr):
    x=643
    solid('床架',x,y,70,53,.07,.29,'wood',2)
    solid('床垫',x,y,68,51,.29,.45,'cream',3)
    solid('软包床头',677,y,4,56,.12,.98,'fabric',1)
    solid('被面',x-7,y,53,52,.45,.52,clr,2)
    solid('床尾巾',x-24,y,12,52,.52,.535,'sage',1)
    for yy in [y-13,y+13]:solid('枕头',667,yy,14,22,.45,.57,'cream',3)
    for yy in [y-36,y+36]:
        solid('床头柜',671,yy,15,15,.04,.48,'wood',2)
        solid('台灯底座',671,yy,4,4,.48,.65,'walnut',-1)
        solid('台灯罩',671,yy,8,8,.65,.79,'cream',-1)
room='主卧';bed(417,'sheet')
rect('窗边长凳',589,465,663,480,.04,.38,'light')
rect('长凳软垫',590,466,662,480,.38,.45,'cream')
rect('床头灯带',677,382,678,450,.99,1.015,'glow',True)
room='次卧'
# In the doorway view the bed runs lengthwise to the left of the window desk.
solid('带抽屉床架',594,207,36,71,.035,.32,'light',2)
solid('儿童床垫',594,207,35,70,.32,.49,'cream',2)
solid('浅色被面',594,201,35,56,.49,.535,'sheet',2)
solid('绿色床尾巾',594,187,35,16,.535,.55,'mint',1)
solid('枕头',594,232,26,12,.49,.58,'cream',2)
for yy in [185,219]:
    rect('床下抽屉',612,yy,613,yy+19,.09,.26,'cream')
    rect('嵌入拉手',613,yy+5,613.4,yy+15,.17,.19,'metal')
for z in [.48,.67,.86]:
    solid('床边软包',575,207,3,70,z,z+.185,'light',1)
rect('窗边书桌',612,162,678,178,.72,.77,'light')
rect('书桌侧板',674,163,678,178,.02,.72,'light')
seat(641,190,0)
for z in [1.19,1.57]:
    rect('床边置物板',573,168,581,197,z,z+.045,'light',True)
    for y in [174,178,183]:
        rect('儿童读物',575,y,579,y+2,z+.045,z+.19,'mint',True)
for tag,y in [('主卧',338),('次卧',250)]:
    room=tag
    for i in range(4):rect('衣柜',609+i*17,y,625.9+i*17,y+17,.015,2.30,'light',True)
room='书房'
rect('靠墙工作台',339,366,363,462,.71,.78,'light')
for yy in [367,457]:
    rect('桌下抽屉柜',340,yy,360,yy+5,.04,.71,'wood')
for yy in [386,409,432]:
    rect('显示屏支架',345,yy,348,yy+2,.78,.97,'metal')
    rect('显示器',345,yy-9,346.2,yy+10,.96,1.30,'ink')
    rect('屏幕',346.2,yy-8,346.5,yy+9,.98,1.28,'display')
rect('键盘',350,403,355,417,.78,.80,'metal')
seat(373,408,-90)
rect('工位墙板',338,366,340,461,.12,2.40,'wood',True)
for yy in [366,401,459]:
    rect('陈列架侧板',339,yy,350,yy+1.1,1.32,2.35,'wood',True)
for z in [1.40,1.84,2.28]:
    rect('陈列架',339,366,350,460,z,z+.045,'wood',True)
    rect('层架灯带',349,367,350,459,z-.02,z,'glow',True)
    for y in [373,377,381,424,428]:
        rect('藏书',341,y,348,y+2.6,z+.045,z+.22,'sage',True)
room='厨房'
for x,y,X,Y in [(451,162,469,229),(469,162,546,183),(546,162,565,228)]:
    rect('地柜',x,y,X,Y,.06,.85,'light');rect('操作台',x,y,X,Y,.85,.89,'ink')
for yy in [164,188,212]:
    rect('吊柜',452,yy,464,yy+16,1.48,2.54,'light',True)
rect('通顶电器柜',548,218,565,228,.04,2.54,'wood',True)
rect('嵌入电器面板',547,218,548,228,1.02,1.49,'ink',True)
rect('水槽',497,166,524,181,.89,.903,'metal');rect('水槽内胆',499,167,522,179,.903,.908,'wet')
rect('龙头',510,164,512,170,.90,1.10,'metal')
rect('灶台',549,191,563,221,.89,.91,'ink')
for yy in [198,214]:solid('炉圈',556,yy,8,8,.91,.925,'metal',-1)
def bath(x,y):
    solid('坐便器',x,y,12,19,.02,.40,'ceramic',-1)
    solid('座圈',x,y+1,8,12,.40,.42,'wet',-1)
    solid('水箱',x,y-8,12,4,.15,.68,'ceramic',1)
def sink(x,y):
    solid('浴室柜',x,y,18,14,.12,.80,'wood',1)
    solid('洗手盆',x,y,18,14,.80,.85,'ceramic',2)
    solid('盆内',x,y,12,8,.85,.86,'wet',-1)
room='主卫';bath(629,294);sink(600,288)
rect('淋浴底盘',646,277,679,331,0,.04,'glass')
rect('淋浴隔断底框',644,277,645,332,.02,.07,'metal')
for y in [277,329]:
    rect('淋浴隔断立柱',644,y,645,y+1,.07,2.05,'metal',True)
rect('淋浴隔断横梁',644,277,645,330,2.02,2.05,'metal',True)
rect('镜柜',590,275,611,278,1.00,1.77,'glass',True)
room='客卫';sink(399,216)
solid('坐便器',405,180,21,13,.02,.4,'ceramic',-1)
solid('座圈',406,180,13,9,.4,.42,'wet',-1)
rect('水箱',390,173,395,187,.02,.66,'ceramic')
rect('淋浴底盘',390,135,442,161,0,.04,'glass')
rect('客卫镜柜',390,202,393,229,.99,1.78,'glass',True)
for x in [391,421,441]:
    rect('淋浴门框',x,161,x+1,162,.04,2.02,'metal',True)
rect('淋浴门横梁',391,161,442,162,2.0,2.03,'metal',True)
# Metric, SketchUp-compatible COLLADA. Separate scene nodes by room and object.
def el(p,tag,**attrs):return E.SubElement(p,tag,attrs)
def txt(p,tag,value,**attrs):q=el(p,tag,**attrs);q.text=value;return q
root=E.Element('COLLADA',xmlns='http://www.collada.org/2005/11/COLLADASchema',version='1.4.1')
asset=el(root,'asset')
for key in ['created','modified']:txt(asset,key,'2026-12-03T00:00:00Z')
el(asset,'unit',name='meter',meter='1');txt(asset,'up_axis','Z_UP')
fx=el(root,'library_effects');mats=el(root,'library_materials')
for c in sorted({i[5] for i in items}):
    effect=el(fx,'effect',id='fx'+c);profile=el(effect,'profile_COMMON');lam=el(el(profile,'technique',sid='common'),'lambert')
    txt(el(lam,'diffuse'),'color',' '.join(str(int(c[k:k+2],16)/255) for k in (0,2,4))+' 1')
    el(el(mats,'material',id='m'+c,name='M'+c),'instance_effect',url='#fx'+c)
geo=el(root,'library_geometries');scene=el(el(root,'library_visual_scenes'),'visual_scene',id='Home');groups={}
for i,(room,n,pts,b,t,c,_) in enumerate(items):
    g='g'+str(i);mesh=el(el(geo,'geometry',id=g,name=n),'mesh');src=el(mesh,'source',id=g+'p');k=len(pts)
    txt(src,'float_array',' '.join(str(v) for z in [b,t] for x,y in pts for v in [x,y,z]),id=g+'a',count=str(k*6))
    acc=el(el(src,'technique_common'),'accessor',source='#'+g+'a',count=str(k*2),stride='3')
    for axis in 'XYZ':el(acc,'param',name=axis,type='float')
    el(el(mesh,'vertices',id=g+'v'),'input',semantic='POSITION',source='#'+g+'p')
    faces=[list(reversed(range(k))),list(range(k,2*k))]+[[j,(j+1)%k,(j+1)%k+k,j+k] for j in range(k)]
    poly=el(mesh,'polylist',count=str(len(faces)),material='surf');el(poly,'input',semantic='VERTEX',source='#'+g+'v',offset='0')
    txt(poly,'vcount',' '.join(str(len(f)) for f in faces));txt(poly,'p',' '.join(str(j) for f in faces for j in f))
    if room not in groups:groups[room]=el(scene,'node',id='room'+str(len(groups)),name=room)
    node=el(groups[room],'node',id='n'+str(i),name=n)
    ig=el(node,'instance_geometry',url='#'+g);el(el(el(ig,'bind_material'),'technique_common'),'instance_material',symbol='surf',target='#m'+c)
el(el(root,'scene'),'instance_visual_scene',url='#Home')
E.ElementTree(root).write(out/'apartment-99sqm.dae',encoding='utf-8',xml_declaration=True)
with TemporaryDirectory() as work:
    model = Path(work) / 'data.json'
    pixels = Path(work) / 'preview.rgba'
    model.write_text(json.dumps(items, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    subprocess.run(['node', source_dir / 'save.cjs', model, out / 'index.html', pixels], check=True)
    subprocess.run([
        'magick', '-size', '1500x1200', '-depth', '8', 'rgba:' + str(pixels),
        '-resize', '1200x960', '-strip', out / 'axonometric-preview.png'
    ], check=True)
print(f'已生成 {len(items)} 个模型对象，输出目录为 {out}')
