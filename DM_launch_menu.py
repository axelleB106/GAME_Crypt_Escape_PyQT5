import sys
import random
from PyQt5.QtWidgets import QApplication, QLabel, QVBoxLayout, QWidget, QGridLayout, QPushButton, QAbstractButton, QSpacerItem
from PyQt5.QtGui import QPixmap, QPainter, QFont, QPalette, QColor, QPalette, QColor, QPixmap,QCursor, QFontDatabase, QBrush,QImage
from PyQt5.QtCore import Qt, pyqtSignal, QRect,QEvent, QSize, QTimer

# ===== make old relative paths (e.g. "IHM/...") work no matter where you launch =====
from pathlib import Path
import os

PROJECT_ROOT = Path(__file__).resolve().parents[2]  # -> ...\PROGRAMMATION
os.chdir(PROJECT_ROOT)

# Optional: quick sanity prints (delete later)
print("CWD ->", os.getcwd())
print("BG exists?", (PROJECT_ROOT / "IHM/BOULANGER_AXELLE_DM_12_04_24/Images/Main_menu.jpg").exists())
# ================================================================================

#=======================================================================================================
#WIDGET CLASSES
class Start_button(QAbstractButton): 
    def __init__(self, picture, parent=None):
        super().__init__(parent)
        self.setMouseTracking(True)
        self.setPicture(QPixmap(picture))

    def setPicture(self, picture):
        self.picture = picture
        self.update()

    def sizeHint(self):
        return self.picture.size()

    def paintEvent(self, e):
        painter = QPainter(self)
        painter.drawPixmap(180,-10, self.picture)

class Torches(QLabel):
    cleared = pyqtSignal(int)        
    def __init__(self ,parent=None):
        super().__init__(parent)
        self.setCursor(QCursor(Qt.PointingHandCursor)) 
        self.setMouseTracking(True)
        self.setPixmap(QPixmap("IHM/BOULANGER_AXELLE_DM_12_04_24/Images/torch.png"))

    def mousePressEvent(self, event): #When the torch is pressed it hides it and emits a signal to update the timer (key, torche_bleu and door use the same principle)
        self.hide()
        added_time =3
        self.cleared.emit(added_time)            
        self.setMouseTracking(False)

class Torche_Bleu(QLabel):
    cleared = pyqtSignal(int)        
    def __init__(self ,parent=None):
        super().__init__(parent)
        self.setCursor(QCursor(Qt.PointingHandCursor)) 
        self.setMouseTracking(True)
        self.setPixmap(QPixmap("IHM/BOULANGER_AXELLE_DM_12_04_24/Images/torch_blue.png"))

    def mousePressEvent(self, event):
            self.hide()
            added_time =5
            self.cleared.emit(added_time)
            self.setMouseTracking(False)

class Key(QLabel):
    found = pyqtSignal()        
    def __init__(self ,parent=None):
        super().__init__(parent)
        self.setCursor(QCursor(Qt.PointingHandCursor)) 
        self.setMouseTracking(True)
        self.setPixmap(QPixmap("IHM/BOULANGER_AXELLE_DM_12_04_24/Images/key.png"))

    def mousePressEvent(self, event):
            self.hide()
            self.found.emit()
            self.setMouseTracking(False)
     
class Door(QLabel):
    open = pyqtSignal()        
    def __init__(self ,parent=None):
        super().__init__(parent)
        self.setCursor(QCursor(Qt.PointingHandCursor)) 
        self.setMouseTracking(True)
        self.setPixmap(QPixmap("IHM/BOULANGER_AXELLE_DM_12_04_24/Images/door.png"))

    def mousePressEvent(self, event):
            self.open.emit()

class GAME_OVER(QLabel):         
    def __init__(self ,parent=None):
        super().__init__(parent)
        self.setPixmap(QPixmap("IHM/BOULANGER_AXELLE_DM_12_04_24/Images/you_died.png"))

class Quitter(QPushButton):
    def __init__ (self,texte):
            super().__init__(texte)
            self.setCursor(QCursor(Qt.PointingHandCursor)) 
            QFontDatabase.addApplicationFont("IHM/BOULANGER_AXELLE_DM_12_04_24/aver/Aver.ttf")
            self.setStyleSheet("""
            QPushButton {
            Background-color : #000000;
            color:#FFF5EE;
            font-size: 25px;
            font-family:Aver;
            border: 2pxsolid #000000;
            border-radius: 10px;
            padding:20px 40px;  
            }
            QPushButton:hover {
                color: #8B0000;
                font-size: 26px;
            }
            """)

class Rejouer(QPushButton):
    def __init__ (self,texte):
            super().__init__(texte)
            self.setCursor(QCursor(Qt.PointingHandCursor))
            QFontDatabase.addApplicationFont("IHM/BOULANGER_AXELLE_DM_12_04_24/aver/Aver.ttf")
            self.setStyleSheet("""
            QPushButton {
            Background-color : #000000;
            color:#FFF5EE;
            font-size: 25px;
            font-family:Aver;
            border: 2pxsolid #000000;
            border-radius: 10px;
            padding:20px 40px;  
            }
            QPushButton:hover {
                color: #8B0000;
                font-size: 26px;
            }
            """)

class Timer_Display(QLabel):
    def __init__ (self,texte):
            super().__init__(texte)
            QFontDatabase.addApplicationFont("IHM/BOULANGER_AXELLE_DM_12_04_24/aver/Aver.ttf")
            self.setStyleSheet("""
            color:#FFF5EE;
            font-size: 18px;
            font-family:Aver;
            padding:20px 40px;  
            """)

class Locked(QLabel):
    def __init__ (self,texte):
            super().__init__(texte)
            QFontDatabase.addApplicationFont("IHM/BOULANGER_AXELLE_DM_12_04_24/aver/Aver.ttf")
            self.setStyleSheet("""
            color:#FFF5EE;
            font-size: 22px;
            font-family:Aver;
            padding:20px 40px;  
            """)

class KeyInInventory(QLabel):
    def __init__ (self,texte):
            super().__init__(texte)
            QFontDatabase.addApplicationFont("IHM/BOULANGER_AXELLE_DM_12_04_24/aver/Aver.ttf")
            self.setStyleSheet("""
            color:#FFD700;
            font-size: 20px;
            font-family:Aver;
            padding:20px 40px;  
            """)

class Winner(QLabel):
    def __init__ (self,texte):
            super().__init__(texte)
            QFontDatabase.addApplicationFont("IHM/BOULANGER_AXELLE_DM_12_04_24/aver/Aver.ttf")
            self.setStyleSheet("""
            color:#923B10;
            font-size: 120px;
            font-family:Aver;
            padding:20px 40px;  
            """)

class Rules(QPainter):
    def __init__ (self,texte):
            super().__init__(texte)
            QFontDatabase.addApplicationFont("IHM/BOULANGER_AXELLE_DM_12_04_24/aver/Aver.ttf")
            self.im_Rules = QPixmap('IHM/BOULANGER_AXELLE_DM_12_04_24/Images/im_rules.png').scaled(400,400)
            self.setPen(QColor("#000000"))  # Couleur du texte
            self.setFont(QFont("Aver", 13))  # Police et taille du texte
            self.drawText(QRect(0, -45, self.im_Rules.width(), 200), Qt.AlignCenter, "Synopsis")
            self.setFont(QFont("Aver", 8))  # Police et taille du texte
            self.drawText(QRect(0, 30, self.im_Rules.width(), 200), Qt.AlignCenter, "Vous êtes un explorateur perdu dans une crypte \nlugubre. Vous savez qu'il existe une porte menant\n à l'extérieur, mais celle-ci est fermée à clé.\n De plus, il ne vous reste que 10 secondes avant \nque votre torche ne s'éteigne. Une fois plongé dans \nla pénombre, il n'y aura plus aucune échappatoire. \nHeureusement, des torches reposent sur les murs de \n la crypte.Ramassez-les pour survivre plus longtemps.")
            self.setFont(QFont("Aver", 13))  # Police et taille du texte
            self.drawText(QRect(0, 110, self.im_Rules.width(), 200), Qt.AlignCenter, "Comment jouer")
            self.setFont(QFont("Aver", 8))  # Police et taille du texte
            self.drawText(QRect(0, 200, self.im_Rules.width(), 200), Qt.AlignCenter, "Cliquez sur la lueur rouge pour commencer. \n Clic gauche sur les objets pour interagir avec eux :\n Torches rouges : +3 secondes \n Torches bleues : +5 secondes \n Attention, les Torches bleues disparaissent si vous les manquez !\n Pour vous déplacer de salle en salle, utilisez les touches suivantes :\n Avancer :  z\n Reculer : s \n Gauche : q \n Droite : d ")
            self.end()

#=======================================================================================================
    #Main menu where we launch the game
class MainMenu(QWidget):
    def __init__(self):
        super().__init__()

        self.setMouseTracking(True)
        
        self.setWindowTitle("Crypt Explorer")
        self.setGeometry(400,180,480,800)
        
        self.layout = QVBoxLayout() #le layout principal

    #===================================================================================================
        #DECORATION

        #images
        Backround_init = QImage("IHM/BOULANGER_AXELLE_DM_12_04_24/Images/Main_menu.jpg")
        self.Backround = Backround_init.scaled(QSize(480, 800))

        self.im_Rules = QPixmap('IHM/BOULANGER_AXELLE_DM_12_04_24/Images/im_rules.png').scaled(400,400)
        self.text_Rules = Rules(self.im_Rules)

        im_Glowing_entrance = QPixmap('IHM/BOULANGER_AXELLE_DM_12_04_24/Images/Entrance.png')
        im_Entrance_hover = QPixmap('IHM/BOULANGER_AXELLE_DM_12_04_24/Images/Entrance_hover.png')

        #backround
        self.mypalette = self.palette()
        self.mypalette.setBrush(QPalette.Window,QBrush(self.Backround))
        self.setPalette(self.mypalette)

        #spacers
        self.horizontalSpacer = QSpacerItem(100,175)
        self.horizontalSpacer.setAlignment(Qt.AlignTop)

        #Text
        self.Rules = QLabel("")
        self.Rules.setPixmap(self.im_Rules)
        self.Rules.setAlignment(Qt.AlignCenter)

        
    #===================================================================================================
        #BUTTON CREATION
        self.btn_Glowing_entrance = Start_button(im_Glowing_entrance)
        self.btn_Entrance_hover = Start_button(im_Entrance_hover,self)
    #====================================================================================================
        #LAYOUT 
        self.layout.addWidget(self.btn_Glowing_entrance)
        self.layout.addWidget(self.btn_Entrance_hover)
        self.layout.addItem(self.horizontalSpacer) 
        self.layout.addWidget(self.Rules)

        self.setLayout(self.layout)
        self.btn_Entrance_hover.hide()

    #====================================================================================================
        #METHODES
        self.btn_Entrance_hover.clicked.connect(self.Start_playing)
        self.launched =0 #bug avoider

    #Mouse Tracker    
    def event(self, event):
        
        if (event.type() == QEvent.Close):
            if self.launched ==1:
                sys.exit()

        if (event.type() == QEvent.MouseMove):
            x = event.x()#Récupére la position x du curseur
            y = event.y() #Récupère la position y du curseur
            #print("x",x,"y",y)
            if 225 <= x and x <=300 and 25<=y and y<= 100: 
                self.setCursor(QCursor(Qt.PointingHandCursor))
                #print("pos entrance x", x)
                #print("pos entrance y", y)
                self.btn_Glowing_entrance.hide()
                self.btn_Entrance_hover.show()
            else:
                self.setCursor(QCursor(Qt.ArrowCursor))
                self.btn_Entrance_hover.hide()
                self.btn_Glowing_entrance.show()

        # On permet à QWidget, une fois que j'ai fait mes propres traitements des evenements, de continuer à traiter cet evenement comme il avait prévu de le faire
        return super().event(event)
    
    #Launch the game and disable the launching button to avoid bugs
    def Start_playing (self):
        self.launched =1 #verify if the game has already been lauched once to avoid bugs
        self.crypt = Crypt_Window()
        self.crypt.show()
        self.crypt.leaving_crypt.connect(self.call_back) #enable the launching button if the game window closes
        self.crypt.leaving_all.connect(self.close) #close everything
        self.crypt.restarting.connect(self.Start_playing) #restart the Start_playing function to lauch the game
        self.btn_Entrance_hover.setEnabled(False) 
        self.setGeometry(200,180,480,800)

    def call_back(self):
        self.btn_Entrance_hover.setEnabled(True)
        self.setGeometry(400,180,480,800)

    def close(self):
        sys.exit()

#=======================================================================================================
    #Game window 
class Crypt_Window(QWidget): 
    leaving_crypt = pyqtSignal()
    leaving_all = pyqtSignal()
    restarting = pyqtSignal()
    def __init__(self): 
        super().__init__()

        self.setMouseTracking(True)

        self.setWindowTitle("Echape toi de la crypte !")
        self.setGeometry(700,200,1000,700)
    
        self.layout = QGridLayout()
        self.layout.setContentsMargins(0,0,0,0)
        self.layout.setSpacing(20)

        self.souslayout = QGridLayout()
        self.souslayout.setSpacing(40)

    #===================================================================================================
        #DECORATION 

        #room images 
        self.im_Room_1 = QImage("IHM/BOULANGER_AXELLE_DM_12_04_24/Images/room_1.jpg")
        self.Room_1 = self.im_Room_1.scaled(QSize(1000,700))
        self.im_Room_2 = QImage("IHM/BOULANGER_AXELLE_DM_12_04_24/Images/room_2.jpg")
        self.Room_2 = self.im_Room_2.scaled(QSize(1000,700))
        self.im_Room_3 = QImage("IHM/BOULANGER_AXELLE_DM_12_04_24/Images/room_3.jpg")
        self.Room_3 = self.im_Room_3.scaled(QSize(1000,700))
        self.im_Room_4 = QImage("IHM/BOULANGER_AXELLE_DM_12_04_24/Images/room_4.jpg")
        self.Room_4 = self.im_Room_4.scaled(QSize(1000,700))
        self.im_Room_5 = QImage("IHM/BOULANGER_AXELLE_DM_12_04_24/Images/room_5.jpg")
        self.Room_5 = self.im_Room_5.scaled(QSize(1000,700))
        self.im_Room_6 = QImage("IHM/BOULANGER_AXELLE_DM_12_04_24/Images/room_6.jpg")
        self.Room_6 = self.im_Room_6.scaled(QSize(1000,700))
        self.im_Room_7 = QImage("IHM/BOULANGER_AXELLE_DM_12_04_24/Images/room_7.jpg")
        self.Room_7 = self.im_Room_7.scaled(QSize(1000,700))
        self.im_Room_8 = QImage("IHM/BOULANGER_AXELLE_DM_12_04_24/Images/room_8.jpg")
        self.Room_8 = self.im_Room_8.scaled(QSize(1000,700))

        self.im_end = QImage("IHM/BOULANGER_AXELLE_DM_12_04_24/Images/end1.jpg")
        self.end = self.im_end.scaled(QSize(1000,700))

        #backround
        self.mypalette = self.palette() 
        self.mypalette.setBrush(QPalette.Window,QBrush(self.Room_1))
        self.setPalette(self.mypalette)
        
        #end messages
        self.Game_over = GAME_OVER()
        self.Game_over.setAlignment(Qt.AlignVCenter)

        self.you_win = Winner("You Survided")
        self.you_win.setAlignment(Qt.AlignVCenter)

        #Button
        self.Quitter_button = Quitter("Close Game")
        self.Quitter_button.clicked.connect(self.exit)

        self.Rejouer_button = Rejouer("Play Again")
        self.Rejouer_button.clicked.connect(self.retry)

    #============================================================================================================================
        #Key and Door attributes 

        self.key_room_randomizer = random.randint(1, 8)
        #print("room where the key is ", self.key_room_randomizer)
        self.door_room_randomizer = random.randint(1,8)
        #print("room where the door is ", self.door_room_randomizer)

        self.randomize_key()
        self.randomize_door()
        self.key_found = False
        self.door_found = False

    #============================================================================================================================
        #LAYOUT 

        self.souslayout.addWidget(self.Quitter_button,0,0, Qt.AlignRight)
        self.souslayout.addWidget(self.Rejouer_button,0,1,Qt.AlignLeft)
        self.Quitter_button.resize(30, 50)
        self.Rejouer_button.resize(30,50)

        self.layout.addLayout(self.souslayout,2,2)
        self.layout.addWidget(self.Game_over,1,2)
        self.layout.addWidget(self.you_win,1,2)

        self.Quitter_button.hide()
        self.Rejouer_button.hide() 
        self.Game_over.hide()
        self.you_win.hide()
        
        self.setLayout(self.layout)

    #======================================================================================================================
        #METHODES
        self.Timer() #start the timer as soon as the window is lauched

        self.horizontalMove_compteur = 0 #shows in what room we are based on our movements
        self.VerticalMove_compteur = 0 #shows in what room we are based on our movements

        #signal to initialize torch creation
        self.first_time_in_room_2 = True
        self.first_time_in_room_3 = True
        self.first_time_in_room_4 = True
        self.first_time_in_room_5 = True
        self.first_time_in_room_6 = True
        self.first_time_in_room_7 = True
        self.first_time_in_room_8 = True

        #lists created to remember our torches position when changing room
        self.Room_1_Torch1, self.Room_1_Torch2 = self.Torches_positionning()
        #print(self.Room_1_Torch1)
        #print(self.Room_1_Torch2)


    def event(self, event): #Emits keyboard info to know where to move
        
        if (event.type() == QEvent.KeyPress) and self.door_found == False:
            touche = event.text()
            #print("une touche", touche, "a été enfoncée")
            if touche == "z" or touche == "Z":
                self.MoveFoward()
            if touche == "s" or touche == "S":
                self.MoveBackward()
            if touche == "q"or touche == "Q":
                self.MoveLeft()
            if touche == "d" or touche == "D":
                self.MoveRight()
        
        if (event.type() == QEvent.Close): #when the window closes -main menu centers and start_button is available again
            self.leaving_crypt.emit()
            #print("La fenetre se ferme")

        # On permet à QWidget, une fois que j'ai fait mes propres traitements des evenements, de continuer à traiter cet evenement comme il avait prévu de le faire
        return super().event(event)
    
    #==============================================================================================================================
        #TIMER 
    def Timer(self): 
        self.count_seconds = 10 #start the game with only 10 seconds left
        self.flag_Timer = True #timer is starting

        self.Timer = QTimer(self)

        self.Timer_label = Timer_Display(self)

        self.Timer_label.setGeometry(75, 100, 250, 70)

        self.Timer_label.setText(str(self.count_seconds))

        #make it so the timer is activated every seconds (1000 millisecond)
        self.Timer.timeout.connect(self.Timer_creation) 
        self.Timer.start(1000)

    def Timer_creation(self):
        if self.flag_Timer: #is True ?
            self.count_seconds-= 1 #if timer activated it counts backwards
 
        self.decompte = str(self.count_seconds)
        self.Timer_label.setText(self.decompte)

        if self.count_seconds == 0: #when it hits 0 everything disapear and you loose
            self.cleaning_up()
            self.mypalette.setColor(QPalette.Window, QColor('Black'))  
            self.setPalette(self.mypalette)
            self.Quitter_button.show()
            self.Rejouer_button.show()
            self.Game_over.show()

    def Add_to_timer1(self, param1): #because of param1 - cannot add another variable to simplify the function (didn't find a way how)
        self.count_seconds += param1
        self.decompte = str(self.count_seconds)
        self.Timer_label.setText(self.decompte) 
        #because I couldn't figure out how to add another var I had to verify every room ->but it works /its the same for timer2 and timerbleu
        #adding another variable could also have made it possible to put everything into one function instead of creating timer2 and timerbleu
        #but it works
        if self.horizontalMove_compteur == 0 and self.VerticalMove_compteur == 0:
            self.Room_1_Torch1 = []
        if self.horizontalMove_compteur == 1 and self.VerticalMove_compteur == 0:
            self.Room_5_Torch1 = []
        if self.horizontalMove_compteur == 2 and self.VerticalMove_compteur == 0:
            self.Room_4_Torch1 = []
        if self.horizontalMove_compteur == 0 and self.VerticalMove_compteur == 1:
            self.Room_2_Torch1 = []
        if self.horizontalMove_compteur == 1 and self.VerticalMove_compteur == 1:
            self.Room_8_Torch1 = []
        if self.horizontalMove_compteur == 0 and self.VerticalMove_compteur == -1:
            self.Room_3_Torch1 = []
        if self.horizontalMove_compteur == 1 and self.VerticalMove_compteur == -1:
            self.Room_7_Torch1 = []
        if self.horizontalMove_compteur == 2 and self.VerticalMove_compteur == -1:
            self.Room_6_Torch1 = []
        #print("supposed empty",self.Room_1_Torch1)

    def Add_to_timer2(self, param1):
        self.count_seconds += param1
        self.decompte = str(self.count_seconds)
        self.Timer_label.setText(self.decompte)
        if self.horizontalMove_compteur == 0 and self.VerticalMove_compteur == 0:
            self.Room_1_Torch2 = []
        if self.horizontalMove_compteur == 1 and self.VerticalMove_compteur == 0:
            self.Room_5_Torch2 = []
        if self.horizontalMove_compteur == 2 and self.VerticalMove_compteur == 0:
            self.Room_4_Torch2 = []
        if self.horizontalMove_compteur == 0 and self.VerticalMove_compteur == 1:
            self.Room_2_Torch2 = []
        if self.horizontalMove_compteur == 1 and self.VerticalMove_compteur == 1:
            self.Room_8_Torch2 = []
        if self.horizontalMove_compteur == 0 and self.VerticalMove_compteur == -1:
            self.Room_3_Torch2 = []
        if self.horizontalMove_compteur == 1 and self.VerticalMove_compteur == -1:
            self.Room_7_Torch2 = []
        if self.horizontalMove_compteur == 2 and self.VerticalMove_compteur == -1:
            self.Room_6_Torch2 = []
    
    def Add_to_timer_bleu(self,param1):
        self.count_seconds += param1
        self.decompte = str(self.count_seconds)
        self.Timer_label.setText(self.decompte)

    def Key_flag_Timer(self): #purement esthetique - same principle as Timer and Timer_creation
        self.count_seconds_key = 1
        self.flag_Timer_key = True
        self.Timer_key = QTimer(self)
        self.Timer_key.timeout.connect(self.Timer_key_creation)
        self.Timer_key.start(1000)

    def Timer_key_creation(self): #purement esthetique
        if self.flag_Timer_key: #is True ?
            self.count_seconds_key-= 1
        if self.count_seconds_key == 0:
            self.add_on.hide()
            #print("found")
            self.Timer_key.stop()
    #==============================================================================================================================
        #TORCHES
    def Torches_positionning(self): #place Torchs and fillers (to make it more pretty)
        #To much function need to see if it's possible to interact with the two torchs based on their position and not their name
        #couldn't figure out how so I made different lists to avoid bugs
        self.pos_Torch1 = []
        self.pos_Torch2 = []
        self.pos_Torch_bleu = []
        for i in range(0,6):
            fillers = QLabel("~")
            self.layout.addWidget(fillers, 0, i)

        self.Torches_creation()

        for i in range(0,6):
            fillers = QLabel("~")
            self.layout.addWidget(fillers, 6, i)

        return self.pos_Torch1, self.pos_Torch2

    def Torches_creation(self): #creates torches at a random position
        for i in range(0, random.randint(0, 3)): #between 0 and 2 per room
            if i == 1:
                self.im_torchs1 = Torches()
                grid_positionH = random.randint(1, 5)
                grid_positionV = random.randint(1, 6)
                self.layout.addWidget(self.im_torchs1, grid_positionH, grid_positionV)
                self.pos_Torch1.append(grid_positionV)
                self.pos_Torch1.append(grid_positionH)
                self.im_torchs1.cleared.connect(self.Add_to_timer1)    
                #self.im_torchs1.cleared.connect(self.Suppr_pos_Torch(1)) 

            if i == 2:
                self.im_torchs2 = Torches()       
                grid_positionH = random.randint(1, 5)
                grid_positionV = random.randint(1, 6)
                self.layout.addWidget(self.im_torchs2, grid_positionH, grid_positionV)
                self.pos_Torch2.append(grid_positionV)
                self.pos_Torch2.append(grid_positionH)
                self.im_torchs2.cleared.connect(self.Add_to_timer2)    
                #self.im_torchs2.cleared.connect(self.Suppr_pos_Torch(2))

        for i in range(0, random.randint(0, 5)): #one chance in four to spawn
            if i == 4:
                self.im_torch_bleu = Torche_Bleu()
                grid_positionH = random.randint(1, 5)
                grid_positionV = random.randint(1, 6)
                self.layout.addWidget(self.im_torch_bleu, grid_positionH, grid_positionV)
                self.pos_Torch_bleu.append(grid_positionV)
                self.pos_Torch_bleu.append(grid_positionH)
                self.im_torch_bleu.cleared.connect(self.Add_to_timer_bleu)  

    def Clear_torches(self,torch1, torch2): #clear the torchs from the last room
        if torch1 != []:   
            self.im_torchs1.setMouseTracking(False)
            self.im_torchs1.hide()
        if torch2 != []:
            self.im_torchs2.setMouseTracking(False)
            self.im_torchs2.hide()
        if self.pos_Torch_bleu != []:
            self.im_torch_bleu.setMouseTracking(False)
            self.im_torch_bleu.hide()
    #==============================================================================================================================
        #KEY
    def place_key(self,room): #show the key if the room correspond to the random number it was attributed at first
        if self.key_found:
             return
        if self.key_room_randomizer == room:
            self.hidden_key.show()
        else:
             self.hidden_key.hide()
            
    def randomize_key(self): #create the key and attribute its position
        self.hidden_key = Key()
        self.hidden_key.found.connect(self.plus_key)
        self.key_V, self.key_H = random.randint(1, 6),random.randint(1, 5)
        self.layout.addWidget(self.hidden_key, self.key_H, self.key_V )
        if self.key_room_randomizer != 1:
            self.hidden_key.hide() 
    
    def plus_key(self): #add an effect when collecting the key
        self.key_found = True
        self.hidden_key.setMouseTracking(False)
        self.add_on = KeyInInventory("Key +1")
        self.layout.addWidget(self.add_on, self.key_H, self.key_V)
        self.Key_flag_Timer()          
    #==============================================================================================================================
        #DOOR
    def place_door(self,room): #show the door if the room correspond to the random number it was attributed at first
        if self.door_room_randomizer == room:
            self.hidden_door.show()
            return
        else:
             self.hidden_door.hide()

    def randomize_door(self): #create the door and attribute its position
        self.hidden_door = Door()
        self.hidden_door.open.connect(self.finish)
        self.layout.addWidget(self.hidden_door, 3, 2)
        if self.door_room_randomizer != 1:
            self.hidden_door.hide() 

    def finish (self): #you win if you got the key
        if self.key_found == False: #reminder for the player to find the key first
            self.add_on = Locked("The door is locked")
            self.layout.addWidget(self.add_on, 3, 2)
            self.Key_flag_Timer()
        else:
            self.cleaning_up() #clean up every widget and you win !
            self.mypalette.setBrush(QPalette.Window,QBrush(self.end))
            self.setPalette(self.mypalette)
            self.you_win.show()
            self.Quitter_button.show()
            self.Rejouer_button.show()
    
    def door_room(self): #same issue as Add_to_timer - resolves a bug
        if self.horizontalMove_compteur == 0 and self.VerticalMove_compteur == 0:
            return self.Room_1_Torch1, self.Room_1_Torch2
        if self.horizontalMove_compteur == 1 and self.VerticalMove_compteur == 0:
            return self.Room_5_Torch1, self.Room_5_Torch2
        if self.horizontalMove_compteur == 2 and self.VerticalMove_compteur == 0:
            return self.Room_4_Torch1, self.Room_4_Torch2
        if self.horizontalMove_compteur == 0 and self.VerticalMove_compteur == 1:
            return self.Room_2_Torch1, self.Room_2_Torch2
        if self.horizontalMove_compteur == 1 and self.VerticalMove_compteur == 1:
            return self.Room_8_Torch1, self.Room_8_Torch2
        if self.horizontalMove_compteur == 0 and self.VerticalMove_compteur == -1:
            return self.Room_3_Torch1, self.Room_3_Torch2
        if self.horizontalMove_compteur == 1 and self.VerticalMove_compteur == -1:
            return self.Room_7_Torch1, self.Room_7_Torch2
        if self.horizontalMove_compteur == 2 and self.VerticalMove_compteur == -1:
            return self.Room_6_Torch1, self.Room_6_Torch2

    def cleaning_up(self): #remove every widget from the window and stops the timer
            self.setMouseTracking(False)
            self.door_found = True
            final_torch1, final_torch2 = self.door_room()
            #print(final_torch1,final_torch2)
            self.Clear_torches(final_torch1,final_torch2)
            self.Timer.stop()
            self.hidden_key.hide()
            self.Timer_label.hide()
            self.hidden_door.hide()
    #==============================================================================================================================
        #Button RETRY and EXIT
    def exit(self): 
        #print("exit")
        self.hide()
        self.leaving_all.emit()

    def retry(self):
        #print("retry")
        self.hide()
        self.restarting.emit()
        
    #==============================================================================================================================
        #Movements Methodes
    def MoveFoward(self):
        if self.horizontalMove_compteur == 0 and self.VerticalMove_compteur == 0: #access to room5
            self.mypalette.setBrush(QPalette.Window,QBrush(self.Room_5))
            self.setPalette(self.mypalette)
            self.horizontalMove_compteur +=1

            #clear torches from last room
            self.Clear_torches(self.Room_1_Torch1,self.Room_1_Torch2)

            #put back torchs that were not picked up ==> cannot put everything in an another function to avoid repetition because some var used are created within the function
            if self.first_time_in_room_5 == False:
                if self.Room_5_Torch1 != []:
                    self.im_torchs1 = Torches()
                    self.layout.addWidget(self.im_torchs1, self.Room_5_Torch1[1],self.Room_5_Torch1[0])
                    self.im_torchs1.cleared.connect(self.Add_to_timer1)           
                if self.Room_5_Torch2 != []:
                    self.im_torchs2 = Torches()
                    self.layout.addWidget(self.im_torchs2, self.Room_5_Torch2[1],self.Room_5_Torch2[0])
                    self.im_torchs2.cleared.connect(self.Add_to_timer2)

            #create new torches
            if self.first_time_in_room_5 == True:
                self.Room_5_Torch1, self.Room_5_Torch2 = self.Torches_positionning()
                self.first_time_in_room_5 = False

            self.place_key(5)
            self.place_door(5)
            return
        
        if self.horizontalMove_compteur == 1 and self.VerticalMove_compteur == 0: #access to room4
            self.mypalette.setBrush(QPalette.Window,QBrush(self.Room_4))
            self.setPalette(self.mypalette)
            self.horizontalMove_compteur +=1

            #clear torches from last room
            self.Clear_torches(self.Room_5_Torch1,self.Room_5_Torch2)

            #put back torchs that were not picked up
            if self.first_time_in_room_4 == False:
                if self.Room_4_Torch1 != []:
                    self.im_torchs1 = Torches()
                    self.layout.addWidget(self.im_torchs1, self.Room_4_Torch1[1],self.Room_4_Torch1[0])
                    self.im_torchs1.cleared.connect(self.Add_to_timer1)           
                if self.Room_4_Torch2 != []:
                    self.im_torchs2 = Torches()
                    self.layout.addWidget(self.im_torchs2, self.Room_4_Torch2[1],self.Room_4_Torch2[0])
                    self.im_torchs2.cleared.connect(self.Add_to_timer2)

            #create new torches
            if self.first_time_in_room_4 == True:
                self.Room_4_Torch1, self.Room_4_Torch2 = self.Torches_positionning()
                self.first_time_in_room_4 = False
            self.place_key(4)
            self.place_door(4)
            return
        
        if self.horizontalMove_compteur == 0 and self.VerticalMove_compteur == -1: #access to room7
            self.mypalette.setBrush(QPalette.Window,QBrush(self.Room_7))
            self.setPalette(self.mypalette)
            self.horizontalMove_compteur +=1

            #clear torches from last room
            self.Clear_torches(self.Room_3_Torch1,self.Room_3_Torch2)
            
            #put back torchs that were not picked up
            if self.first_time_in_room_7 == False:
                if self.Room_7_Torch1 != []:
                    self.im_torchs1 = Torches()
                    self.layout.addWidget(self.im_torchs1, self.Room_7_Torch1[1],self.Room_7_Torch1[0])
                    self.im_torchs1.cleared.connect(self.Add_to_timer1)           
                if self.Room_7_Torch2 != []:
                    self.im_torchs2 = Torches()
                    self.layout.addWidget(self.im_torchs2, self.Room_7_Torch2[1],self.Room_7_Torch2[0])
                    self.im_torchs2.cleared.connect(self.Add_to_timer2)

            #create new torches
            if self.first_time_in_room_7 == True:
                self.Room_7_Torch1, self.Room_7_Torch2 = self.Torches_positionning()
                self.first_time_in_room_7 = False
            self.place_key(7)
            self.place_door(7)
            return
        
        if self.horizontalMove_compteur == 1 and self.VerticalMove_compteur == -1: #access to room6
            self.mypalette.setBrush(QPalette.Window,QBrush(self.Room_6))
            self.setPalette(self.mypalette)
            self.horizontalMove_compteur +=1

            #clear torches from last room
            self.Clear_torches(self.Room_7_Torch1,self.Room_7_Torch2)

            #put back torchs that were not picked up
            if self.first_time_in_room_6 == False:
                if self.Room_6_Torch1 != []:
                    self.im_torchs1 = Torches()
                    self.layout.addWidget(self.im_torchs1, self.Room_6_Torch1[1],self.Room_6_Torch1[0])
                    self.im_torchs1.cleared.connect(self.Add_to_timer1)           
                if self.Room_6_Torch2 != []:
                    self.im_torchs2 = Torches()
                    self.layout.addWidget(self.im_torchs2, self.Room_6_Torch2[1],self.Room_6_Torch2[0])
                    self.im_torchs2.cleared.connect(self.Add_to_timer2)

            #create new torches
            if self.first_time_in_room_6 == True:
                self.Room_6_Torch1, self.Room_6_Torch2 = self.Torches_positionning()
                self.first_time_in_room_6 = False
            self.place_key(6)
            self.place_door(6)
            return
        
    def MoveBackward(self):
        if self.horizontalMove_compteur == 1 and self.VerticalMove_compteur == 0: #access to room 1
            self.mypalette.setBrush(QPalette.Window,QBrush(self.Room_1))
            self.setPalette(self.mypalette)
            self.horizontalMove_compteur -=1

            #clear torches from last room
            self.Clear_torches(self.Room_5_Torch1,self.Room_5_Torch2)

            #put back torchs that were not picked up
            #print("liste", self.Room_1_Torch1)
            if self.Room_1_Torch1 != []:
                self.im_torchs1 = Torches()
                self.layout.addWidget(self.im_torchs1, self.Room_1_Torch1[1],self.Room_1_Torch1[0])
                self.im_torchs1.cleared.connect(self.Add_to_timer1)           
            if self.Room_1_Torch2 != []:
                self.im_torchs2 = Torches()
                self.layout.addWidget(self.im_torchs2, self.Room_1_Torch2[1],self.Room_1_Torch2[0])
                self.im_torchs2.cleared.connect(self.Add_to_timer2) 
            self.place_key(1)
            self.place_door(1)
            return
        
        if self.horizontalMove_compteur == 2 and self.VerticalMove_compteur == 0: #access to room 5
            self.mypalette.setBrush(QPalette.Window,QBrush(self.Room_5))
            self.setPalette(self.mypalette)
            self.horizontalMove_compteur -=1

            #clear torches from last room
            self.Clear_torches(self.Room_4_Torch1,self.Room_4_Torch2)

            #put back torchs that were not picked up
            if self.Room_5_Torch1 != []:
                self.im_torchs1 = Torches()
                self.layout.addWidget(self.im_torchs1, self.Room_5_Torch1[1],self.Room_5_Torch1[0])
                self.im_torchs1.cleared.connect(self.Add_to_timer1)           
            if self.Room_5_Torch2 != []:
                self.im_torchs2 = Torches()
                self.layout.addWidget(self.im_torchs2, self.Room_5_Torch2[1],self.Room_5_Torch2[0])
                self.im_torchs2.cleared.connect(self.Add_to_timer2)
            self.place_key(5)
            self.place_door(5)
            return
        
        if self.horizontalMove_compteur == 1 and self.VerticalMove_compteur == -1: #access to room3
            self.mypalette.setBrush(QPalette.Window,QBrush(self.Room_3))
            self.setPalette(self.mypalette)
            self.horizontalMove_compteur -=1

            #clear torches from last room
            self.Clear_torches(self.Room_7_Torch1,self.Room_7_Torch2)

            #put back torchs that were not picked up
            if self.Room_3_Torch1 != []:
                self.im_torchs1 = Torches()
                self.layout.addWidget(self.im_torchs1, self.Room_3_Torch1[1],self.Room_3_Torch1[0])
                self.im_torchs1.cleared.connect(self.Add_to_timer1)           
            if self.Room_3_Torch2 != []:
                self.im_torchs2 = Torches()
                self.layout.addWidget(self.im_torchs2, self.Room_3_Torch2[1],self.Room_3_Torch2[0])
                self.im_torchs2.cleared.connect(self.Add_to_timer2)
            self.place_key(3)
            self.place_door(3)
            return
        
        if self.horizontalMove_compteur == 2 and self.VerticalMove_compteur == -1: #access to room7
            self.mypalette.setBrush(QPalette.Window,QBrush(self.Room_7))
            self.setPalette(self.mypalette)
            self.horizontalMove_compteur -=1

            #clear torches from last room
            self.Clear_torches(self.Room_6_Torch1,self.Room_6_Torch2)

            #put back torchs that were not picked up
            if self.Room_7_Torch1 != []:
                self.im_torchs1 = Torches()
                self.layout.addWidget(self.im_torchs1, self.Room_7_Torch1[1],self.Room_7_Torch1[0])
                self.im_torchs1.cleared.connect(self.Add_to_timer1)           
            if self.Room_7_Torch2 != []:
                self.im_torchs2 = Torches()
                self.layout.addWidget(self.im_torchs2, self.Room_7_Torch2[1],self.Room_7_Torch2[0])
                self.im_torchs2.cleared.connect(self.Add_to_timer2)
            self.place_key(7)
            self.place_door(7)
            return
        
    def MoveLeft(self):
        if self.horizontalMove_compteur == 0 and self.VerticalMove_compteur == 1: #acces to room1
            self.mypalette.setBrush(QPalette.Window,QBrush(self.Room_1))
            self.setPalette(self.mypalette)
            self.VerticalMove_compteur -=1

            #clear torches from last room
            self.Clear_torches(self.Room_2_Torch1,self.Room_2_Torch2)
            #put back torchs that were not picked up
            if self.Room_1_Torch1 != []:
                self.im_torchs1 = Torches()
                self.layout.addWidget(self.im_torchs1, self.Room_1_Torch1[1],self.Room_1_Torch1[0])
                self.im_torchs1.cleared.connect(self.Add_to_timer1)           
            if self.Room_1_Torch2 != []:
                self.im_torchs2 = Torches()
                self.layout.addWidget(self.im_torchs2, self.Room_1_Torch2[1],self.Room_1_Torch2[0])
                self.im_torchs2.cleared.connect(self.Add_to_timer2)
            self.place_key(1)
            self.place_door(1)
            return 
        
        if self.horizontalMove_compteur == 0 and self.VerticalMove_compteur == 0: #access to room3
            self.mypalette.setBrush(QPalette.Window,QBrush(self.Room_3))
            self.setPalette(self.mypalette)
            self.VerticalMove_compteur -=1

            #clear torches from last room
            self.Clear_torches(self.Room_1_Torch1,self.Room_1_Torch2)

            #put back torchs that were not picked up
            if self.first_time_in_room_3 == False:
                if self.Room_3_Torch1 != []:
                    self.im_torchs1 = Torches()
                    self.layout.addWidget(self.im_torchs1, self.Room_3_Torch1[1],self.Room_3_Torch1[0])
                    self.im_torchs1.cleared.connect(self.Add_to_timer1)           
                if self.Room_3_Torch2 != []:
                    self.im_torchs2 = Torches()
                    self.layout.addWidget(self.im_torchs2, self.Room_3_Torch2[1],self.Room_3_Torch2[0])
                    self.im_torchs2.cleared.connect(self.Add_to_timer2)

            #create new torches
            if self.first_time_in_room_3 == True:
                self.Room_3_Torch1, self.Room_3_Torch2 = self.Torches_positionning()
                self.first_time_in_room_3 = False
            self.place_key(3)
            self.place_door(3)
            return
        
        if self.horizontalMove_compteur == 1 and self.VerticalMove_compteur == 1: #access to room 5
            self.mypalette.setBrush(QPalette.Window,QBrush(self.Room_5))
            self.setPalette(self.mypalette)
            self.VerticalMove_compteur -=1

            #clear torches from last room
            self.Clear_torches(self.Room_8_Torch1,self.Room_8_Torch2)

            #put back torchs that were not picked up
            if self.Room_5_Torch1 != []:
                self.im_torchs1 = Torches()
                self.layout.addWidget(self.im_torchs1, self.Room_5_Torch1[1],self.Room_5_Torch1[0])
                self.im_torchs1.cleared.connect(self.Add_to_timer1)           
            if self.Room_5_Torch2 != []:
                self.im_torchs2 = Torches()
                self.layout.addWidget(self.im_torchs2, self.Room_5_Torch2[1],self.Room_5_Torch2[0])
                self.im_torchs2.cleared.connect(self.Add_to_timer2)
            self.place_key(5)
            self.place_door(5)
            return
        
    def MoveRight(self):
        if self.horizontalMove_compteur == 0 and self.VerticalMove_compteur == -1: #access to room 1
            self.mypalette.setBrush(QPalette.Window,QBrush(self.Room_1))
            self.setPalette(self.mypalette)
            self.VerticalMove_compteur +=1

            #clear torches from last room
            self.Clear_torches(self.Room_3_Torch1,self.Room_3_Torch2)

            #put back torchs that were not picked up
            if self.Room_1_Torch1 != []:
                self.im_torchs1 = Torches()
                self.layout.addWidget(self.im_torchs1, self.Room_1_Torch1[1],self.Room_1_Torch1[0])
                self.im_torchs1.cleared.connect(self.Add_to_timer1)           
            if self.Room_1_Torch2 != []:
                self.im_torchs2 = Torches()
                self.layout.addWidget(self.im_torchs2, self.Room_1_Torch2[1],self.Room_1_Torch2[0])
                self.im_torchs2.cleared.connect(self.Add_to_timer2)
            self.place_key(1)
            self.place_door(1)
            return
        
        if self.horizontalMove_compteur == 0 and self.VerticalMove_compteur == 0: #access to room 2
            self.mypalette.setBrush(QPalette.Window,QBrush(self.Room_2))
            self.setPalette(self.mypalette)
            self.VerticalMove_compteur +=1

            #clear torches from last room
            self.Clear_torches(self.Room_1_Torch1,self.Room_1_Torch2)

            #put back torchs that were not picked up
            if self.first_time_in_room_2 == False:
                if self.Room_2_Torch1 != []:
                    self.im_torchs1 = Torches()
                    self.layout.addWidget(self.im_torchs1, self.Room_2_Torch1[1],self.Room_2_Torch1[0])
                    self.im_torchs1.cleared.connect(self.Add_to_timer1)           
                if self.Room_2_Torch2 != []:
                    self.im_torchs2 = Torches()
                    self.layout.addWidget(self.im_torchs2, self.Room_2_Torch2[1],self.Room_2_Torch2[0])
                    self.im_torchs2.cleared.connect(self.Add_to_timer2)

            #create new torches
            if self.first_time_in_room_2 == True:
                self.Room_2_Torch1, self.Room_2_Torch2 = self.Torches_positionning()
                self.first_time_in_room_2 = False
            self.place_key(2)
            self.place_door(2)
            return
        
        if self.horizontalMove_compteur == 1 and self.VerticalMove_compteur == 0: #access to room 8 
            self.mypalette.setBrush(QPalette.Window,QBrush(self.Room_8))
            self.setPalette(self.mypalette)
            self.VerticalMove_compteur +=1

            #clear torches from last room
            self.Clear_torches(self.Room_5_Torch1,self.Room_5_Torch2)

            #put back torchs that were not picked up
            if self.first_time_in_room_8 == False:
                if self.Room_8_Torch1 != []:
                    self.im_torchs1 = Torches()
                    self.layout.addWidget(self.im_torchs1, self.Room_8_Torch1[1],self.Room_8_Torch1[0])
                    self.im_torchs1.cleared.connect(self.Add_to_timer1)           
                if self.Room_8_Torch2 != []:
                    self.im_torchs2 = Torches()
                    self.layout.addWidget(self.im_torchs2, self.Room_8_Torch2[1],self.Room_8_Torch2[0])
                    self.im_torchs2.cleared.connect(self.Add_to_timer2)

            #create new torches
            if self.first_time_in_room_8 == True:
                self.Room_8_Torch1, self.Room_8_Torch2 = self.Torches_positionning()
                self.first_time_in_room_8 = False
            self.place_key(8)
            self.place_door(8)
            return
    #==================================================================================================================================

app = QApplication(sys.argv)

window = MainMenu()
window.show() 

sys.exit(app.exec_())

#Crypt layout if you are curious:
"""
            6  4
            |  |
            7  5--8
            |  |
            3--1--2
"""