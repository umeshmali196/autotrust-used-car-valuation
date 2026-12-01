from PIL import Image, ImageDraw, ImageFont

W,H=1200,1430
im=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(im)
def font(size,bold=False):
    path='C:/Windows/Fonts/arialbd.ttf' if bold else 'C:/Windows/Fonts/arial.ttf'
    return ImageFont.truetype(path,size)
def center(text,y,f,fill):
    box=d.textbbox((0,0),text,font=f); d.text(((W-(box[2]-box[0]))/2,y),text,font=f,fill=fill)
def wrap(text, max_width, f):
    words=text.split(); lines=[]; cur=''
    for word in words:
        trial=(cur+' '+word).strip()
        if d.textbbox((0,0),trial,font=f)[2] <= max_width: cur=trial
        else: lines.append(cur); cur=word
    if cur: lines.append(cur)
    return lines
def box(y, title, subtitle, fill, outline='#2F75B5', x=190, width=820, height=125):
    d.rounded_rectangle((x,y,x+width,y+height),radius=18,fill=fill,outline=outline,width=3)
    center(title,y+22,font(30,True),'#17365D')
    lines=wrap(subtitle,width-50,font(20))
    sy=y+70
    for line in lines:
        center(line,sy,font(20),'#2B2B2B'); sy+=25
def arrow(y1,y2):
    x=600; d.line((x,y1,x,y2-15),fill='#2F75B5',width=5)
    d.polygon([(x,y2),(x-10,y2-18),(x+10,y2-18)],fill='#2F75B5')
center('AutoTrust Research Execution Process',36,font(38,True),'#1F4E79')
center('Design-and-build research approach',92,font(21),'#4A5560')
items=[
('1. Problem Analysis','Identify information asymmetry and early purchase-decision needs.','#D9EAF7'),
('2. Artifact Analysis','Review the React/Vite client, Flask API, SQLite, and rule/model components.','#EAF3FA'),
('3. System Design','Define decision-report layers, workflows, data persistence, and safeguards.','#D9EAF7'),
('4. Implementation','Develop valuation, inspection, market, risk, cost, listing, comparison, and admin modules.','#EAF3FA'),
('5. Verification Planning','Define functional test cases and future empirical evaluation measures.','#D9EAF7')]
ys=[175,390,605,820,1035]
for i,(title,sub,fill) in enumerate(items):
    box(ys[i],title,sub,fill)
    if i<4: arrow(ys[i]+130,ys[i+1]-20)
arrow(1170,1230)
box(1250,'6. Documented Prototype and Future Evaluation Plan','Working prototype with documented scope, limitations, and planned evaluation.','#DCE6D2','#70AD47',130,940,135)
im.save('AutoTrust_Research_Execution_Process.png',optimize=True)
