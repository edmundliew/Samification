from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white
from reportlab.lib.utils import ImageReader
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from PIL import Image
import html

OUT=Path(__file__).resolve().parent
SHOTS=OUT.parent/'review-media'
FONT='/System/Library/Fonts/Supplemental/Arial.ttf'
BOLD='/System/Library/Fonts/Supplemental/Arial Bold.ttf'
pdfmetrics.registerFont(TTFont('Guide',FONT))
pdfmetrics.registerFont(TTFont('GuideBold',BOLD))
pdfmetrics.registerFontFamily('Guide',normal='Guide',bold='GuideBold',italic='Guide',boldItalic='GuideBold')
W,H=842,1191
INK=HexColor('#15383D'); MUTED=HexColor('#4C6268'); TEAL=HexColor('#006D70')
PALE=HexColor('#EAF6F4'); LINE=HexColor('#D5E4E2'); ORANGE=HexColor('#A95116')
STYLE=ParagraphStyle('body',fontName='Guide',fontSize=14,leading=19,textColor=INK)
SMALL=ParagraphStyle('small',parent=STYLE,fontSize=11,leading=15,textColor=MUTED)

def para(c,text,x,top,width,style=STYLE):
    p=Paragraph(text,style); _,h=p.wrap(width,2000);p.drawOn(c,x,top-h);return top-h

def rect(c,x,y,w,h,fill=PALE,r=12):
    c.setFillColor(fill);c.roundRect(x,y,w,h,r,fill=1,stroke=0)

def text(c,t,x,y,size=14,bold=False,color=INK):
    c.setFillColor(color);c.setFont('GuideBold' if bold else 'Guide',size);c.drawString(x,y,t)

def dot(c,n,x,y,fill=TEAL):
    c.setFillColor(fill);c.circle(x,y,14,fill=1,stroke=0)
    c.setFillColor(white);c.setFont('GuideBold',13);c.drawCentredString(x,y-4,str(n))

def step(c,n,title,body,x,top,width):
    dot(c,n,x+14,top-13)
    bottom=para(c,'<b>'+title+'</b>',x+40,top,width-40)
    return para(c,body,x+40,bottom-7,width-40)-17

def header(c,role,title,sub):
    c.setFillColor(TEAL);c.rect(0,H-15,W,15,fill=1,stroke=0)
    text(c,'SAMIFICATION  /  '+role.upper(),42,H-53,12,True,TEAL)
    text(c,title,42,H-98,33,True)
    para(c,sub,42,H-118,750)
    c.setStrokeColor(LINE);c.line(42,H-164,W-42,H-164)

def footer(c,note):
    c.setStrokeColor(LINE);c.line(42,77,W-42,77)
    para(c,note,42,67,750,SMALL)
    text(c,'Training guide | 28 November 2026 | Use fictional records in this release',42,20,10,color=MUTED)

def shot(c,path,x,y,w,h,crop=None):
    # Crop only the screenshot viewport through the PDF clipping path.
    im=Image.open(path); iw,ih=im.size
    box=crop or (0,0,iw,ih)
    left,top,right,bottom=box; sw,sh=right-left,bottom-top
    scale=min(w/sw,h/sh); dw,dh=sw*scale,sh*scale
    ox=x+(w-dw)/2;oy=y+(h-dh)/2
    c.saveState()
    clip=c.beginPath();clip.roundRect(ox,oy,dw,dh,8);c.clipPath(clip,stroke=0)
    c.drawImage(ImageReader(im),ox-left*scale,oy-(ih-bottom)*scale,iw*scale,ih*scale)
    c.restoreState()
    c.setStrokeColor(LINE);c.setLineWidth(.8);c.roundRect(ox,oy,dw,dh,8,stroke=1,fill=0)
    return ox,oy,dw,dh

def caption(c,t,x,top,w):
    para(c,t,x,top,w,SMALL)

# Administrator
p=OUT/'samification-administrator-guide.pdf';c=canvas.Canvas(str(p),pagesize=(W,H))
c.setTitle('Samification - Administrator step-by-step guide')
header(c,'Administrator','Manage staff access','For the approved administrator using the separate browser portal.')
rect(c,42,947,758,61)
para(c,'<b>Before you start</b>  Obtain the portal address and an approved administrator account from the project owner. Public deployment of this portal has not been verified.',56,994,730)
shot(c,OUT/'assets/samification-admin-portal.png',70,640,702,286,crop=(322,102,958,663))
caption(c,'Actual administrator portal sign-in screen from the local preview.',70,629,702)
dot(c,1,540,689)
left=[
(1,'Open the administrator portal','Use the address supplied by the owner. Enter your email and password, then select <b>Sign in</b>.'),
(2,'Check the requester and ward','In <b>Pending requests</b>, verify the person and the ward requested before making a decision.'),
(3,'Approve or reject','Choose <b>Approve clinician</b> or <b>Reject request</b>. Read the decision summary, enter a reason and select <b>Confirm decision</b>.')
]
right=[
(4,'Check the saved decision','Confirm the updated request or membership status. Refresh if the save did not complete.'),
(5,'Manage existing access','Under <b>Clinician ward access</b>, use <b>Suspend access</b> or <b>Resume access</b>, with a reason. Check the ward before confirming.'),
(6,'Review the audit and sign out','Inspect the <b>Access audit history</b> history. Use <b>Sign out</b> when finished. A browser reload also loses this portal session.')
]
for items,x in [(left,42),(right,433)]:
    y=587
    for n,t,b in items:y=step(c,n,t,b,x,y,367)
rect(c,42,93,758,64)
para(c,'<b>Access rule</b>  Email verification and email domain do not approve a role. Ward creation and new administrator provisioning require the project owner.',56,144,730)
footer(c,'Portal actions after sign-in are described from the implemented workflow. Ask the owner for help if the portal address is unavailable.')
c.showPage();c.save()

# Clinician
p=OUT/'samification-clinician-guide.pdf';c=canvas.Canvas(str(p),pagesize=(W,H))
c.setTitle('Samification - Clinician step-by-step guide')
header(c,'Clinician / staff','Assign, hand over, review','Use a clinician device and a separate patient device for connected testing.')
rect(c,42,963,758,45)
para(c,'<b>Connected navigation</b>  Staff sign-in → Patients → select the correct admission. Account and Help remain available.',56,995,730)
# Three screenshot strips with full step text to the right
shot(c,SHOTS/'02-ipad-medication-review.png',42,712,300,230,crop=(0,410,2064,2310))
caption(c,'Demo screenshot · medication review',42,701,300)
dot(c,2,65,868)
y=945
y=step(c,1,'Sign in and select the admission','Choose <b>Staff sign-in</b>. Use your approved clinician account. Open <b>Patients</b> and verify the ward and admission.',370,y,430)
y=step(c,2,'Import, review and confirm','Use <b>Import fictional medication CSV</b> if needed. Check names, dose, strength, tablet quantity, day periods and directions. Resolve issues, then <b>Confirm regimen</b>.',370,y,430)
shot(c,SHOTS/'02-iphone-assignment.png',42,421,300,251,crop=(0,600,1320,2340))
caption(c,'Demo screenshot · assignment controls',42,410,300)
dot(c,3,65,625)
y=668
y=step(c,3,'Save the challenge assignment','Under <b>Assign current regimen</b>, choose practice or assessment as appropriate, then tap <b>Save challenge assignment</b>.',370,y,430)
y=step(c,4,'Give the patient a fresh code','Open <b>Pair a patient device</b> → <b>Generate pairing code</b> → <b>Copy pairing code</b>. Give the complete code to the patient. It expires in 15 minutes. Paste the text code; QR scanning is not connected.',370,y,430)
shot(c,OUT/'assets/samification-clinician-connected-evidence.png',42,133,300,240,crop=(74,308,719,1108))
caption(c,'Connected screenshot · evidence summary',42,122,300)
dot(c,5,65,327)
y=379
y=step(c,5,'Open the submitted evidence','After the patient finishes and shares, return to the same admission. Tap <b>Review challenge evidence</b> and refresh if needed.',370,y,430)
y=step(c,6,'Inspect attempts and save a review','Compare first attempt, dose accuracy, schedule placement, extras, omissions, retries, hints and references. Inspect the timeline. Enter your review outcome and rationale, then <b>Save review</b>.',370,y,430)
footer(c,'First two screenshots show the fictional demo. Connected controls sit within the admission. Game evidence supports a separate clinician decision under local policy.')
c.showPage();c.save()

# Patient
p=OUT/'samification-patient-guide.pdf';c=canvas.Canvas(str(p),pagesize=(W,H))
c.setTitle('Samification - Patient step-by-step guide')
header(c,'Patient','Play your medication challenge','Keep this guide beside you as you practise on your iPhone or iPad.')
rect(c,42,957,758,51)
para(c,'<b>You need</b>  A fresh game code from your care team. You can join without a staff email account.',56,993,730)
box=shot(c,SHOTS/'03-iphone-tray.png',47,259,315,684)
caption(c,'Actual iPhone tray screenshot.',47,248,315)
caption(c,'Example tray only. Follow your assigned medication reference.',47,230,315)
for n,x,y in [(2,334,795),(3,335,680),(4,335,481),(5,335,421)]:
    dot(c,n,x,y)
y=944
for n,t,b in [
(1,'Join with your code','Choose <b>Play Samification</b>. Paste the full game code from your care team and tap <b>Continue</b>.'),
(2,'Open the challenge and reference','In <b>My challenges</b>, open your assignment and tap <b>Open medication challenge</b>. Read the medication reference.'),
(3,'Choose a time and add tablets','Select Morning, Afternoon, Evening or Bedtime. Tap a medicine image to add one tablet there, or drag the image into a compartment. Swipe sideways to see more medicines.'),
(4,'Adjust the tray','Tap a tablet already in the tray to remove it. <b>Clear all</b> empties the current tray. Previous checked answers are still recorded.'),
(5,'Check and try again','Tap <b>Check my daily tray</b>. Red feedback shows an error. A hint is offered after an error. Adjust the tray and check again. Green feedback shows a correct answer.'),
(6,'Finish and share','After checking the latest tray, tap <b>Finish &amp; share results</b>. Wait for confirmation. Your care team can then review the saved result.')
]:
    y=step(c,n,t,b,391,y,409)
rect(c,42,91,758,101)
para(c,'<b>Need help?</b> Open <b>Help</b> and return to <b>Play</b> to continue. For an expired code, ask your care team for a new one.<br/><br/><b>Keep the session open.</b> Completely closing this version of the app may require a new game code and challenge.',56,178,730)
footer(c,'To explore by yourself, choose Try demo on the welcome screen. Demo records are fictional and stay on that device.')
c.showPage();c.save()
print('Created three single-page A3 guides in',OUT)
