#b10bk------------------------------------------------------------------------------------------------------------------------------------------------------

def b10bk(n,b):
    ch=""
    while n>0:
        r=n%b
        if r<10:
            ch=str(r)+ch
        else:
            ch=chr(r+55)+ch
        n=n//b
    return ch

#bkb10-------------------------------------------------------------------------------------------------------------------------------------------------------

def bkb10(ch,b):
    s=0
    p=1
    for i in range(len(ch)-1,-1,-1):
        if ch[i]<="9":
            s=s+(int(ch[i]))*p
        else:
            s=(s+ord(ch[i])-55)*p
        p=p*b
    return s

#test premier---------------------------------------------------------------------------------------------------------------------------------------------------

def prem(n):
    test=True
    i=2
    if n==2:
        test=True
    else:
        while test==True and i<n :
            if n%i==0:
                test=False
            else:
                i=i+1
    return test

#decomposition premier-------------------------------------------------------------------------------------------------------------------------------------

def decopremier (n):
    ch=""
    r=2
    while n!=1 :
        if n%r==0:
            n=n//r
            ch=ch+str(r)+"*"
        else:
            r=r+1
            while(prem(r)==False):
                r=r+1
    return ch[:len(ch)-1]

#test semi premier premier deviseur est premier)-------------------------------------------------------------------------------------------------------------

def factprem(n):
    a=2
    d=0
    while d==0:
        if n%a==0:
            d=n//a
        else:
            a=a+1
    if prem(d):
        test=True
    else :
        test=False
    return test

#inverse d'une chaine-----------------------------------------------------------------------------------------------------------------------------------------

def inverse(ch):
    ch1=""
    for i in range (len(ch)):
        ch1=ch[i]+ch1
    return(ch1)

#test palaindrome-----------------------------------------------------------------------------------------------------------------------------------------

def palindrome(ch):
    test=True
    i=0
    while i<len(ch)//2 and test==True:
        if ch[i]!=ch[len(ch)-1-i]:
            test=False
        else:
            i=i+1
    return(test)

#PGCD-----------------------------------------------------------------------------------------------------------------------------------------------------

def PGCD(a,b):
    test=True
    while a!=b and test==True :
        r=a%b
        if r!=0:
            a=b
            b=r
        else :
            test=False
    return b
    
#PGCD--------------------------------------------------------------------------------------

def PPCM(a,b):
    x=a
    while x%b!=0:
        x=x+a
    return x

#verif tri sur line ---------------------------------------------------------------

def verifl(m,i,n):
    test=True
    if m[i,0]<m[i,1]:
        j=1
        while j<n and test==True:
            if m[i,j-1]<=m[i,j]:
                print(m[i,j-1],m[i,j])
                j=j+1
            else:
                test=False
            print(test)
    elif m[i,0]>m[i,1]:
        j=1
        while j<n and test==True:
            if m[i,j-1]>=m[i,j]:
                print(m[i,j-1],m[i,j])
                j=j+1
            else:
                test=False
            print(test)
    return(test)
    
#verif tri colone---------------------------------------------------------------------    
    
def verifc(m,i,n):
    test=True
    if m[0,i]<m[1,i]:
        j=1
        while j<n and test==True:
            if m[j-1,i]<=m[j,i]:
                print(m[j-1,i],m[j,i])
                j=j+1
            else:
                test=False
            print(test)
    elif (m[0,i]>m[1,i]):
        j=1
        while j<n and test==True:
            if m[j-1,i]>=m[j,i]:
                print(m[j-1,i],m[j,i])
                j=j+1
            else:
                test=False
            print(test)
    return(test)

#ecrire les line et les colone trie dans un ficher .txt-------------------------------------

def remlire(m,n,p):
    f=open(p,"w")
    for i in range(n):
        if verifl(m,i,n):
            ch="l"+str(i)+"*"
            for e in range (n):
                ch=ch+str(m[i,e])+"-"
            f.write(ch[0:len(ch)-1]+"\n")
        for j in range(n):
            if verifc(m,j,n):
                ch="c"+str(j)+"*"
                for e in range (n):
                    ch=ch+str(m[e,j])+"-"
                f.write(ch[0:len(ch)-1]+"\n")
                print(ch)
    f.close()
    
#tri bulle decr--------------------------------------------------------------------------------------
    
def trie(t,n):
    test=True
    while test==True:
        test=False
        for i in range(n-1):
            if t[i]<t[i+1]:
                aux=t[i+1]
                t[i+1]=t[i]
                t[i]=aux
                test=True
                
#remplir in ficher text---------------------------------------------------------------------------------

def remplir(f,n):
    f=open("fich1.txt","w")
    for i in range (n):
        ch=input("donner ch")
        f.write(ch+"/n")
    f.close()

#afficher un ficher text---------------------------------------------------------------------------------------

def afficher(f,n):
    f=open("fich1.txt","r")
    for i in range (n):
        ch=f.readline()
        ch=ch[:-2]
        print(ch)
    f.close()
    
#remplir ficher dat---------------------------------------------------------------------------------------------------
    
def remplir(n):
    f1=open("non-ficher.dat","w")
    for i in range(n):
        num=input("donner un numéro:")
        dump(num,f1)
    f1.close()
    
#afficher un ficher dat---------------------------------------------------------------------------------------------
    
def afficher():
    f=open("nonFicher.dat","rb")
    ff=True
    while ff==True:
        try:
            e=load(f)
            

        except:
            ff=False
    f.close()
    
#remplir une matris par cadre---------------------------------------------------------------------------------------
#ch="raed"
#matris:
#r|r|r|r|r|r|r|
#r|a|a|a|a|a|r|
#r|a|e|e|e|a|r|
#r|a|e|d|e|a|r|
#r|a|e|e|e|a|r|
#r|a|a|a|a|a|r|
#r|r|r|r|r|r|r|
    
def remplir(m,n):
    for i in range (n//2+1):  
        for j in range(i,n-i):
            m[i,j]=ch[i]
            m[j,i]=ch[i]
            m[n-1-i,j]=ch[i]
            m[j,n-1-i]=ch[i]

#inserrer dans une table widget----------------------------------------------------------------------------------------------------
          
          w.tab.insertRow(i)
            w.tab.setItem(i,0,QTableWidgetItem(ch))
            w.tab.setItem(i,1,QTableWidgetItem(ch1))
            w.tab.setItem(i,2,QTableWidgetItem(ch2))
            i=i+1
            
#recupere d'un combo box--------------------------------------------------------------------------------------------------------
    
    ch=w.cb.currentText()

#recuperer d'un text line------------------------------------------------------------------------------------------------------
    
    ch=w.l1.text()
    
#recuperer d'un check box-------------------------------------------------------------------------------------------------------
    
    w.checkbox.isChecked()
    
#inserrer dans une liste widget------------------------------------------------------------------------------------------------
    
    w.tw.addItem()

#ki yabda 3andek ficher esmou resulta.dat wala faza toufa bel .dat ou 9alek hotha fel table whidget
    
    def afficher():
        f=open("esem el ficher.dat","rb")
        test=True
        i=0
        while test:
            try:
                e=load(f)
                w.tab.insertRow(i)
                w.tab.setItem(i,0,QTableWidgetItem(e[""]))
                w.tab.setItem(i,1,QTableWidgetItem(e[""]))
                w.tab.setItem(i,2,QTableWidgetItem(e[""]))
                i=i+1
            except:
                test=False
        f.close()
    
#ki tabda 3andek ficher resulta.txt wala faza .txt  ou 9alek hotou fi list whidget
        
    def afficher():
         f=open("esem el ficher.txt","r")
        ch=f.readline()
        ch=ch[:len(ch)-1]
        while ch!="":
            w.lw.addItem(ch)
            ch=f.readline()
            ch=ch[:len(ch)-1]
        f.close()
        
#ki tabda 3andek fel resource ficher youfa .dat
def play():
    f=open("esem el ficher.dat","rb")
    test=True
    while test :
        try:
            e=load(f)
            #chte5dem faza lena ekteb ay haja hata ken 3raftech 5aleha fer5a
        except:
            test=False
    f.close()

#ki tabda 3andek fel resource ficher youfa .txt
    
def play():
    f=open("esem el fichet.txt","r")
    ch=f.readline()
    ch=ch[:len(ch)-1]
    while ch!="":
        #chte5dem faza lena ekteb ay haja hata ken 3raftech 5aleha fer5a
        ch=f.readline()
        ch=ch[:len(ch)-1]
    f.close()
