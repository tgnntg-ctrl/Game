"""Hand-shaped silhouettes for Yuta Okkotsu and Rika, with pose-specific offsets."""
def draw_yuta(p, frame):
    ink=(17,24,38); navy=(31,41,62); shade=(47,62,82); seam=(87,116,136)
    white=(244,243,237); lit=(255,252,239); fog=(191,211,216); steel=(124,157,170)
    skin=(242,195,155); blush=(202,148,118); hair=(29,43,53); hairlit=(60,83,94)
    silver=(220,231,225); violet=(170,120,238); gold=(168,137,74)
    denim=(67,75,95); cuff=(152,184,196); cheek=(227,170,142); sole=(169,161,148)
    dx=[0,0,-14,10,3,-1,2,1][frame]
    dy=[0,1,3,4,2,-1,-2,-1][frame]
    def body(points,c):p.poly([(x+dx,y+dy) for x,y in points],c)
    def edge(points,c,w):p.line([(x+dx,y+dy) for x,y in points],c,w)
    # Tapered, independently planted trouser legs.
    stride=[0,0,-3,12,5,0,2,0][frame]
    for sign in (-1,1):
        root=96+dx+sign*7
        knee=96+sign*9+dx*.45+(stride*.35 if sign==1 else 0)
        ankle=96+sign*10+(stride if sign==1 else -stride*.38)
        p.poly([(root-7,63+dy),(root+8,63+dy),(knee+6,92),(ankle+4,117),(ankle-6,118),(knee-5,94)],navy)
        p.poly([(root-5,67+dy),(root+3,70+dy),(knee,92),(ankle-2,116),(ankle-5,116),(knee-4,92)],shade)
        p.poly([(root+1,72+dy),(knee+4,90),(knee+2,102),(knee-1,91)],denim)
        p.line([(knee-3,92),(knee+3,95),(knee,97)],ink,1.5)
        p.poly([(ankle-5,115),(ankle+4,115),(ankle+12,121),(ankle+11,124),(ankle-7,124),(ankle-8,121)],white)
        p.line([(ankle-7,122),(ankle+10,122)],sole,1.5)
        for k in range(3): p.line([(ankle+k,117+k),(ankle+4+k,117.5+k)],shade,.75)
    # The shoulder scabbard sits behind the winter uniform.
    if frame in (0,1,4):
        body([(79,22),(83,19),(92,23),(98,33),(115,79),(112,83),(108,78),(92,39)],navy)
        edge([(82,22),(92,29),(104,64),(110,78)],shade,2)
    # White high-collar tunic, wedge-shaped folds, asymmetric closure.
    body([(85,32),(102,31),(114,36),(119,48),(112,63),(113,70),(104,73),(82,71),(79,65),(80,52),(76,42)],white)
    body([(80,43),(87,42),(85,58),(88,67),(103,69),(113,66),(113,71),(104,74),(82,71),(79,65)],fog)
    body([(104,34),(111,39),(114,49),(110,64),(109,49)],steel)
    body([(83,42),(100,39),(102,55),(95,59),(86,60)],lit)
    edge([(102,32),(105,37),(110,39),(108,49),(107,63),(110,69)],seam,1.0)
    edge([(85,64),(92,66),(102,64)],steel,1)
    edge([(83,69),(89,71),(101,71)],white,1)
    for pos in ((101,33),(108,38)):p.oval((pos[0]+dx,pos[1]+dy),1.55,1.55,gold)
    hands=[(86,49,111,67),(86,49,111,68),(80,54,95,49),(103,54,134,45),(85,50,119,60),(95,49,123,40),(105,53,130,41),(95,50,125,46)]
    leftx,lefty,rightx,righty=hands[frame]
    for start,end,bend in [((82,38),(leftx,lefty),(-7,7)),((111,37),(rightx,righty),(7,9))]:
        arm=[(start[0]+dx,start[1]+dy),(start[0]+bend[0]+dx,start[1]+bend[1]+dy),(end[0]+dx,end[1]+dy)]
        p.line(arm,fog,9)
        p.line([(x-1.5,y-1.8) for x,y in arm],white,6)
        x,y=arm[-1];p.oval((x+1,y+1),3.5,4,skin)
        p.line([(x-2,y-1),(x+2,y-2)],cuff,2)
    if frame in (0,1): edge([(88,33),(85,41),(84,46)],navy,3)
    if frame in (2,3,4,5,6,7):
        tip=[(0,0),(0,0),(80,19),(174,33),(147,56),(150,20),(160,11),(161,22)][frame]
        edge([(rightx-4,righty+2),(rightx,righty),tip],ink,4)
        edge([(rightx+1,righty-1),tip],silver,2.4)
        edge([(rightx+2,righty+1),tip],violet,.75)
        edge([(rightx-3,righty-3),(rightx+1,righty+4)],gold,2)
    # Side-parted hair and rightward three-quarter gaze.
    body([(91,26),(100,25),(102,34),(96,36),(90,33)],skin)
    body([(89,15),(98,12),(105,17),(106,23),(103,29),(99,32),(95,31),(89,26),(87,21)],skin)
    body([(101,17),(105,19),(105,26),(100,31),(97,31),(103,26)],blush)
    body([(85,20),(85,14),(88,9),(94,7),(102,8),(107,13),(107,24),(104,26),(103,17),(99,12),(95,13),(92,17),(90,23),(87,25)],hair)
    edge([(88,16),(89,12),(94,9),(100,9)],hairlit,1.5)
    edge([(94,12),(91,15),(89,20)],hairlit,1)
    edge([(97,18),(100,17),(103,18)],hair,1.2)
    edge([(97,20),(100,19.5),(103,20)],ink,1.2)
    edge([(98,21),(102,21)],white,1)
    p.oval((101+dx,20.8+dy),.92,1.1,ink)
    edge([(103,22),(104,24),(102.5,24.4)],blush,.8)
    body([(95,23),(100,22.6),(100,24.8),(96.5,26)],cheek)
    edge([(98,27),(101,27)],hair,.85)
    p.oval((89+dx,23+dy),1.7,2.1,skin)
    edge([(90,32),(96,34),(103,31)],white,2)
    return [ink,navy,shade,seam,white,lit,fog,steel,skin,blush,hair,hairlit,silver,violet,gold,denim,cuff,cheek,sole]


def draw_rika(p, frame):
    ink=(17,15,29); charcoal=(34,31,49); purple=(56,43,75); dusk=(75,66,98)
    grey=(118,116,139); slate=(151,153,169); pearl=(200,204,209); white=(245,243,229)
    lit=(255,254,242); gum=(99,47,69); wine=(60,23,43); teeth=(234,212,160)
    ivory=(227,229,219); mauve=(109,84,132); blue=(111,126,152); brown=(144,103,109)
    move=[0,2,-4,12,4,1,7,2][frame]
    raise_y=[0,-2,3,-6,-2,-4,-9,-6][frame]
    def poly(points,c):p.poly([(x+move,y+raise_y) for x,y in points],c)
    def line(points,c,w=1):p.line([(x+move,y+raise_y) for x,y in points],c,w)
    def curve(a,b,c,d,col,w):
        p.curve(*[(x+move,y+raise_y) for x,y in (a,b,c,d)],col,w)
    # S-shaped body, split tip, and a ribbed, armored torso.
    poly([(94,59),(112,66),(110,76),(94,89),(94,98),(111,104),(132,96),(140,98),(130,111),(116,116),(132,117),(109,125),(93,125),(74,117),(68,105),(74,88),(85,77)],charcoal)
    curve((98,72),(70,99),(61,117),(103,121),purple,9)
    curve((98,82),(69,103),(86,114),(122,109),mauve,3)
    for k in range(8):
        x=83+(k%4)*7;y=97+k*2.8
        line([(x-3,y),(x,y+1),(x+3,y-1)],purple if k%2 else grey,1)
    poly([(79,30),(91,23),(107,26),(119,39),(111,61),(99,77),(82,75),(73,56),(69,45)],grey)
    poly([(75,35),(90,31),(92,48),(86,61),(84,72),(78,64),(75,51),(70,44)],pearl)
    for k in range(6):
        y=39+k*4.3
        curve((79,y),(83,y+1),(92,y+7),(103-k*.7,y+4),white if k%2==0 else pearl,2.4)
        curve((81,y+1),(88,y+5),(97,y+7),(104-k*.6,y+4),blue if k%2 else dusk,1.4)
    for k in range(5):
        x=78+k*6
        poly([(x-4,42),(x-6,26),(x-3,17-k%2*5),(x+6,28),(x+8,39)],slate)
        line([(x-4,32),(x-4,24),(x-3,18-k%2*5),(x+2,27)],white,1.5)
    # Long arms and individually articulated hooked fingers.
    reach=22 if frame in (3,6) else 0
    for j,(shoulder,elbow,hand) in enumerate([((75,39),(59,64),(56,94)),((111,39),(124,55),(135+reach,59-reach*.48))]):
        curve(shoulder,shoulder,elbow,hand,grey,10)
        curve((shoulder[0]-2,shoulder[1]),(elbow[0]-2,elbow[1]-6),(elbow[0]-4,elbow[1]+5),(hand[0]-1,hand[1]),white,5)
        x,y=hand;poly([(x-5,y-4),(x,y-6),(x+5,y-2),(x+6,y+6),(x-2,y+8),(x-5,y+3)],pearl)
        for k in range(4):
            fx=x-3+k*2.75
            curve((fx,y+3),(fx+4+j*3,y+7),(fx+2+j*6,y+12+k%2*4),(fx+1+j*5,y+17),slate,2.3)
            curve((fx-.6,y+3),(fx+3+j*3,y+7),(fx+1+j*6,y+12+k%2*4),(fx+1+j*5,y+16),white,.9)
    # White layered head shell over a long dark maw, and dense fangs.
    poly([(94,30),(106,26),(115,30),(119,40),(114,50),(108,61),(102,66),(97,54),(93,46)],wine)
    poly([(98,37),(112,32),(115,42),(108,58),(102,62),(97,51)],ink)
    curve((96,41),(101,60),(100,67),(111,55),gum,2.9)
    curve((98,48),(101,59),(102,62),(108,56),brown,1.6)
    poly([(92,41),(92,29),(96,19),(105,17),(115,22),(119,30),(115,40),(108,45),(98,46)],pearl)
    poly([(92,34),(94,25),(101,18),(107,19),(103,30),(98,40)],white)
    poly([(106,19),(114,24),(117,30),(113,34),(109,28)],ivory)
    for k in range(5):
        sx=96+k*4
        curve((sx,22),(sx+5,28),(sx+1,38),(sx-1,44-k*.48),slate,1.7)
        curve((sx-1,22),(sx+4,29),(sx,37),(sx-2,43-k*.48),lit,1)
    for k in range(6):
        x=99+k*2.42;y=45-k*.59
        poly([(x-1,y),(x+1,y-1),(x+1.2,y+5+k%2*2),(x-.3,y+3)],teeth)
    for k in range(4):
        x=101+k*2; y=58-k*2
        poly([(x-1,y),(x+1,y),(x+.7,y-3.9)],pearl)
    return [ink,charcoal,purple,dusk,grey,slate,pearl,white,lit,gum,wine,teeth,ivory,mauve,blue,brown]
