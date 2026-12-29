# Client for SkyChart / Cartes du Ciel server.

![skychart](http://img.shields.io/badge/powered%20by-Skychart_/_Carte_du_Ciel-blue.svg?style=flat)
[![astropy](http://img.shields.io/badge/powered%20by-AstroPy-orange.svg?style=flat)](http://www.astropy.org/) 
[![indilib](http://img.shields.io/badge/powered%20by-Indilib-orange.svg?style=flat)](http://www.indilib.org)

# Examples
```python
from ciboulette.skychart import compoments

# Create cmd
cmd = compoments.compoment()

# Get observatory
cmd.getobs()
print(cmd.data)
OK! LAT:+49d35m00sLON:-00d21m00sALT:100mOBS:France/Telescope

# Get MSG box
cmd.getmsgbox()
print(cmd.data)
OK! AD: 04h08m18.46s DE:+61°52'13.9"  Cat: C* UV Cam   Magnitude:  1.00   20.0 x 20.0 '
Circumpolaire   Culmination: 22h33m40s  AHL:  -6h20m

# Get COORD box 
cmd.getcoordbox()
print(cmd.data)
OK! Az:+00°25'05" Alt:-02°08'55" 
AD:  9h46m00.7s DE:+37°37'52" AHL:-11h58m

# Get INFO box
cmd.getinfobox()
print(cmd.data)
OK! Coord. Alt/Az STG Apparente Telescope 2026-12-29 16h16m21s (CET) Mag :5.5/9.5,0.5' Champ :+234°05'03"

# Get selected object
cmd.getselectedobject()
print(cmd.data)
OK!  02h24m20.33s	+57°15'13.7"	 OC	NGC 884          	__m:     	Dim: 18.2 x 18.2 '	
Flag:v 	Num. stars:00777	Dist:2940.0	Ex. colour:0.56	Age:7.1	pmRA:-2.29	pmDE:-0.63	
rv:-42.64	Fe/H:-0.3		Equinox:now

# All Sky
cmd.allsky()
```
![allsky](allsky.png?raw=true "allsky.png")



# Help
|Commande CDC|Paramètres|Commentaires ou équivalent Interface Utilisateur|Commande python|
| :--- | :--- | :--- | :--- |
|||Import module|from ciboulette.skychart import compoments|
|||Nouvel objet|cmd = compoments.compoment()|
|NEWCHART|nom_carte|Fichier > Nouvelle Carte|cmd.newchart('chartname')|
|CLOSECHART|nom_carte|Fichier > Fermer la Carte|cmd.closechart('chartname')|
|SELECTCHART|nom_carte|Fenêtre > nom_carte|cmd.selectchart('chartname')|
|LISTCHART||Fenêtre|cmd.list()|
|SEARCH|nom_objet|Outil Recherche (Barre principale)|cmd.search(name)|
|GETMSGBOX||Retourne le contenu de la barre d'état|cmd.getmsgbox()|
|GETCOORBOX||Retourne les coordonnées affichées dans la barre d'état|cmd.getcoordbox()|
|GETINFOBOX||Configuration > Configuration du programme > Affichage > Labels - Information sur la carte|cmd.getinfobox()|
|FIND|classe_objet nom_objet|Même chose que search mais permet d'indiquer la classe de l'objet: 0=nébuleuse, 1=na, 2=étoile, 3=étoile, 4=variable, 5=double, 6=comète, 7=astéroïde, 8=planète, 9=constellation, 10=catalogue de ligne|cmd.find()|
|SAVE|nom_fichier|Enregistre la carte courante dans le fichier spécifié|None|
|LOAD|nom_fichier|Charge la carte à partir du fichier|None|
|LOADDEFAULT|nom_fichier|Utilisez cette option pour charger un extrait du fichier de configuration skychart.ini|None|
|SETCAT|path shortname active min max|Ajoute ou modifie un catalogue Catgen. Les champs sont les mêmes que dans la configuration des catalogues|None|
|SHUTDOWN||Quitte le programme|None|
|RESET||Recharge la carte et les options par défaut (même chose que signal HUP)|None|
|PLANETINFO|numéro_de_la_page|Ouvre la fenêtre d'Informations du système solaire à la page donnée|None|
|GETSELECTEDOBJECT||Renvoie des informations sur le dernier objet sélectionné|cmd.getselectedobject()|
|LOADMPCORB|nom_fichier|Charge le fichier d'éléments d’astéroïde au format MPCORB. Le résultat détaillé est disponible dans le fichier [Configuration utilisateur] /​database/LoadAsteroidFile.log|None|
|?||Liste des commandes disponibles|cmd.help()|
|ZOOM+||Voir > Zoom avant|cmd.zoomup()|
|ZOOM-||Voir > Zoom arrière|cmd.zoomdown()|
|MOVEEAST||Clavier flèche gauche|cmd.moveeast()|
|MOVEWEST||Clavier flèche droite|cmd.movewest()|
|MOVENORTH||Clavier flèche haut|cmd.movenorth()|
|MOVESOUTH||Clavier flèche bas|cmd.movesouth()|
|MOVENORTHEAST||Pavé numérique 7 (Sans verrou numérique)|cmd.movenortheast()|
|MOVENORTHWEST||Pavé numérique 9 (Sans verrou numérique)|cmd.movenorthwest()|
|MOVESOUTHEAST||Pavé numérique 1 (Sans verrou numérique)|cmd.movesoutheast()|
|MOVESOUTHWEST||Pavé numérique 3 (Sans verrou numérique)|cmd.movesouthwest()|
|FLIPX||Carte > Tranformation > Miroir Horizontal|cmd.flipx()|
|FLIPY||Carte > Tranformation > Miroir Vertical|cmd.flipy()|
|SETCURSOR|pixX pixY||cmd.setcursor('pixelX pixelY')|
|CENTRECURSOR||Clic droit > Centrer|cmd.centercursor()|
|ZOOM+MOVE||Clic droit > Centrer et Zoom +|cmd.zoomup()|
|ZOOM-MOVE||Clic droit > Centrer et Zoom -|cmd.zoomdown()|
|ROT+||Carte > Tranformation > Rotation à droite|cmd.rotright()|
|ROT-||Carte > Tranformation > Rotation à gauche|cmd.rotleft()|
|SETEQGRID|ON/OFF|Carte > Lignes/Grilles Ajouter la grille équatoriale|cmd.seteqgridon()<br>cmd.seteqgridoff()|
|SETGRID|ON/OFF|Carte > Lignes/Grilles Voir les grilles de coordonnées|cmd.setgirdon()<br>cmd.setgridoff()|
|SETSTARMODE|0/1/2|Configuration > Mode d'affichage > Affichage des étoiles|cmd.setstarmodeligne()<br>cmd.setstarmodephotographic()<br>cmd.setstarmodeparametric()|
|SETNEBMODE|0/1|Configuration > Mode d'affichage > 1Affichage des nébuleuses|cmd.setnebmodeon()<br>cmd.setnebmodeoff()|
|SETAUTOSKY|ON/OFF|Configuration > Configuration du programme > Affichage > Voir la couleur du ciel|cmd.setautoskyon()<br>cmd.setautoskyoff()|
|UNDO||Edition > Défaire|cmd.undo()|
|REDO||Edition > Refaire|cmd.redo()|
|SETPROJ|ALTAZ/EQUAT/GALACTIC/ECLIPTIC|Carte > Système de coordonnées|cmd.projaltaz()<br>cmd.projequat()<br>cmd.projgalatic()<br>cmd.projecliptic()|
|SETFOV|00d00m00s or 00.00|Icône  (champ de vision) ou Icône  (Barre principale)|cmd.setfov('00h00m00s')|
|SETRA|RA:00h00m00s ou 00.00|Icône  (Coordonnées AD)|cmd.setra(('00h00m00s')|
|SETDEC|DEC:+00d00m00s ou 00.00|Icône  (Coordonnées DEC)|cmd.setdec(('00d00m00s')|
|SETOBS|LAT:+00d00m00sLON:+000d00m00s ALT:000mOBS:name|Configuration > Observatoire Attention que la longitude doit être négative vers l'Est. Dans de nombreux cas, vous devez changer le signe de longitude.|cmd.setobs('LAT:+00d00m00sLON:+000d00m00sALT:000mOBS:name')|
|IDCURSOR|||cmd.idcursor()|
|SAVEIMG|PNG/JPEG/BMP Fichiername quality|Fichier > Enregistrer l'image…|None|
|PRINT|PRT/PS/BMP PORTRAIT/LANDSCAPE COLOR/BW filepath|Imprime ou exporte en Postscript ou Bitmap, Fichier → Imprimer et Fichier→ Options imprimante|None|
|SETNORTH||Carte > Voir l'horizon > Nord|cmd.setnorth()|
|SETSOUTH||Carte > Voir l'horizon > Sud|cmd.setsouth()|
|SETEAST||Carte > Voir l'horizon > Est|cmd.seteast()|
|SETWEST||Carte > Voir l'horizon > Ouest|cmd.setwest()|
|SETZENITH||Icône  (Barre de droite)|cmd.setzenith()|
|ALLSKY||Icône  (Barre de droite)|cmd.allsky()|
|REDRAW||Suit toute commande modifiant la carte, nécessaire à sa mise à jour|cmd.redraw()|
|GETCURSOR|||cmd.getcursor()|
|GETEQGRID|||cmd.geteqgrid()|
|GETGRID|||cmd.getgrid()|
|GETSTARMODE|||cmd.getstarmode()|
|GETNEBMODE|||cmd.getnebmode()|
|GETAUTOSKY|||cmd.getautosky()|
|GETPROJ|||cmd.getproj()|
|GETFOV|S/F||cmd.getfov()|
|GETRA|S/F||cmd.getra()|
|GETDEC|S/F||cmd.getdec|
|GETDATE|||cmd.getdate()|
|GETOBS|LAT:+00d00m00sLON:+000d00m00s ALT:000mOBS:name|Attention que la longitude est négative vers l'Est. Dans de nombreux cas, vous devez changer le signe de longitude.|cmd.getobs()|
|SETDATE|yyyy-mm-ddThh:mm:ss or “yyyy-mm-dd hh:mm:ss”|Configuration > Date/Heure|cmd.setdate('yyyy-mm-ddThh:mm:s')|
|SETTZ|Etc/GMT|Configuration > Observatoire (Zone horaire du pays)|cmd.settz('Etc/GMT')<br>cmd.settzutc()|
|GETTZ|||cmd.gettz()|
|SETGRIDNUM|ON/OFF|Configuration > Configuration du programme > Affichage > Lignes - Voir les labels de grille|cmd.setgridnumon()<br>cmd.setgridnumoff()|
|SETCONSTLINE|ON/OFF|Configuration > Configuration du programme > Affichage > Lignes - Figure des constellations|cmd.setconstlineon()<br>cmd.setconstlineoff()|
|SETCONSTBOUNDARY|ON/OFF|Configuration > Configuration du programme > Affichage > Lignes - Limites des Constellations|cmd.setconstboundaryon()<br>cmd.setconstboundaryoff()|
|RESIZE|largeur hauteur|Dimensionne la carte|cmd.resize(width, height)|
|GETRISESET||Heure de lever/transit/coucher pour l'objet sélectionné|cmd.getriseset()|
|MOVESCOPE|RA Dec [00.00]|Déplace le curseur du télescope aux coordonnée. RA en heures décimale.|cmd.movescope('00.00 00.00')|
|MOVESCOPEH|HourAngle Dec [00.00]|Comme MOVESCOPE mais avec l'angle horaire plutôt que l’ascension droite. Angle horaire en heures décimale|None|
|IDCENTER||Identifie l'objet au centre de la carte|cmd.idcenter()|
|IDSCOPE||Identifie l'objet à la position du télescope|cmd.idscope()|
|SHOWPICTURE|ON/OFF|Carte → Voir les objets → Voir les images|cmd.showpictureon()<br>cmd.showpictureoff()|
|SHOWBGIMAGE|ON/OFF|Affiche l'image d'arrière plan|cmd.showbgimageon()<br>cmd.showbgimageoff()|
|LOADBGIMAGE|fits_filename|Charge une nouvelle image FITS, force la mise a jour de l'image si le nom est le même.|None|
|LOADCIRCLE|nom_fichier|Charge une liste de marqueur, comme clic droit - Cercle du chercheur - Charge depuis un fichier|None|
|SETCIRCLE|num diametre rotation offset|Défini un cercle du chercheur, comme Configuration - Affichage - Cercle du chercheur|cmd.setcircle('number diameter angle offset')|
|SETRECTANGLE|num largeur hauteur rotation offset|Défini un rectangle du chercheur, comme Configuration - Affichage - Rectangle du chercheur|cmd.setrectangle('number width height angle offset')|
|SHOWCIRCLE|num_list|Liste séparée par des virgules de cercle a afficher 1,2,…,10|cmd.showcircle('number_list')|
|SHOWRECTANGLE|num_list|Liste séparée par des virgules de rectangle a afficher 1,2,…,10|cmd.showrectangle('number_list')|
|MARKCENTER|ON/OFF|Marque le centre de la carte avec un cercle, comme Voir les marques|cmd.markcenteron()<br>cmd.markcenteroff()|
|GETSCOPERADEC||Retourne les coordonnées du télescope.|cmd.getscoperadec()|
|TRACKTELESCOPE|ON/OFF|Comme le menu Télescope / Suit le télescope.|cmd.tracktelescopeon()<br>cmd.tracktelescopeoff()|
|CONNECTINDI||Connecte le télescope INDI configuré.|cmd.connectindi()|
|DISCONNECTINDI||Déconnecte le télescope INDI.|cmd.disconnectindi()|
|SLEWINDI|RAhr Dec [décimal]|Déplace le télescope INDI aux coordonnées spécifiées.|cmd.slewindi('RAhr Dec')|
|ABORTSLEWINDI||Abandon de la commande de déplacement en cours.|cmd.abortslewindi()|
|SYNCINDI|RAhr Dec [décimal]|Sync du télescope INDI aux coordonnées spécifiées.|cmd.syncindi('RAhr Dec')|
|CONNECTTELESCOPE||Connecte le télescope par défaut.|cmd.connecttelescope()|
|DISCONNECTTELESCOPE||Déconnecte le télescope par défaut.|cmd.disconnecttelescope()|
|SLEW|RAhr Dec [in decimal]|Déplace le télescope par défaut aux coordonnées spécifiées.|cmd.slew('RAhr Dec')|
|ABORTSLEW||Abandon de la commande de déplacement en cours.|cmd.abortslew()|
|SYNC|RAhr Dec [in decimal]|Sync du télescope par défaut aux coordonnées spécifiées.|cmd.sync('RAhr Dec')|
|OBSLISTLOAD|list_file_name||None|
|OBSLISTFIRST|||None|
|OBSLISTLAST|||None|
|OBSLISTNEXT|||None|
|OBSLISTPREV|||None|
|OBSLISTLIMIT|ON/OFF||None|
|OBSLISTAIRMASSLIMIT|[airmass]||None|
|OBSLISTTRANSITLIMIT|[hours]||None|
|OBSLISTTRANSITSIDE|EAST/WEST/BOTH||None|
|GETSCOPERATES||Retourne une liste des vitesses supportée par le télescope|cmd.getscoperates()|
|SCOPEMOVEAXIS|axe(0/1) vitesse|Déplace le télescope le long de (axe) à la (vitesse)|cmd.scopemoveaxisra('speed')<br>cmd.scopemoveaxisdec('speed')|
|SETSCOPEREFRESHRATE|delay [ms]|Rafraîchir la position du télescope chaque (delay) [ms]|None|
|PLANISPHEREDATE|ON/OFF|Afficher ou masquer l'échelle de date de la planisphère|cmd.planisheredateon()<br>cmd.planisheredateoff()|
|PLANISPHERETIME|ON/OFF|Afficher ou masquer l'échelle d'heure de la planisphère|cmd.planisheretimeon()<br>cmd.planisheretimeoff()|
|SETFOVPROJECTION|fov_number HAI/MER/CAR/ARC/TAN/SIN|Définir la projection pour le champ fov_number|None|
|SHOWONLYMERIDIAN|ON/OFF|Afficher uniquement le méridien au lieu de la grille complète|cmd.showonlymeridianon()<br>cmd.showonlymeridianoff()|
|SHOWALWAYSMERIDIAN|ON/OFF|Afficher le méridien pour toutes les projections|cmd.showalwaysmeridianon()<br>cmd.showalwaysmeridianoff()|
|CLEANUPMAP||Supprime toute les sélections et redessine la carte|cmd.cleanupmap()|
|GETCHARTEQSYS||Retourne le système équatorial courant, Date or J2000, B1950,|cmd.getchartaqeqsys()|