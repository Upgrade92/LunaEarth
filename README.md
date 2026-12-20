# LUNA EARTH · Rover Edition

[Im Browser starten](https://upgrade92.github.io/LunaEarth/) · [Offline-Version herunterladen](https://github.com/Upgrade92/LunaEarth/raw/refs/heads/main/LUNA-EARTH-Rover.zip)

Erkunde den Mond im Orbit, lande zu Fuß oder fahre mit dem Lunar Rover über die Oberfläche. Suche nach **Apollo 11** und wähle **Eagle vor Ort ansehen**, um direkt an der Landefähre zu starten. Mit **Landetag** und **Heute** wechselst du zwischen der kompletten Fähre und der verbliebenen Landestufe.

## Gelände vermessen

Suche **Tycho**, klicke auf **Hierher fliegen** und aktiviere **Messen**. Setze zwei Punkte auf gegenüberliegenden Kraterrändern. Jeder weitere Klick verlängert das Profil entlang einer neuen Großkreisstrecke. Bewege den Zeiger über das Diagramm, um die passende Stelle auf dem Mond zu markieren. Über **CSV** kannst du Strecken, Koordinaten, Höhen und Rasterweiten exportieren.

- **Relief** ist die Differenz zwischen höchstem und tiefstem Profilwert.
- **Δ Ende** ist die Höhe am Ziel abzüglich der Höhe am Start.
- **LOLA** liefert Modellhöhen über der Referenzkugel. Die Werte werden interpoliert. Die angezeigte nord-südliche Rasterweite reicht je nach Strecke und Datenverfügbarkeit von rund 118 m bis 1,9 km. Formen unterhalb der Rasterweite lassen sich damit nicht zuverlässig vermessen.
- **LROC** liefert die Bilder. NAC-Mosaike erreichen regional die WMTS-Stufe 16. Die Pixelgröße des Kachelrasters ist unabhängig von der Genauigkeit des Höhenmodells.

## Auf den Spuren der Apollo-Missionen

Wähle die Vor-Ort-Ansicht von Apollo 11, 12, 14, 15, 16 oder 17. Tippe auf die Fähre, Flagge oder Messstation, um ein Experiment kennenzulernen. Die Fähren stehen an den Landekoordinaten. Flaggen und Instrumente sind zur Erkundung in der Nähe gruppiert. Die vier Geophone bei Apollo 17 veranschaulichen das Lunar Seismic Profiling Experiment. Die Beschriftungen lassen sich über **Ebenen** ausblenden.

Der Rover zeigt die Entfernung zur örtlichen oder nächstgelegenen Apollo-Landefähre. Er steht als Erkundungsfahrzeug an allen Landeorten bereit.

## Bedienung

| Eingabe | Funktion |
| --- | --- |
| Ziehen, Mausrad | Globus drehen und zoomen |
| Rechtsklick und ziehen | Blick neigen |
| Astronaut oder Rover | Am Blickziel landen oder losfahren |
| W A S D oder Pfeiltasten | Gehen oder fahren |
| Leertaste | Zu Fuß springen, im Rover bremsen |
| R oder E | Einsteigen oder im Stand aussteigen |
| C | Fahrersitz und Außenansicht wechseln |
| Esc | Zurück in den Orbit |

## Lokal starten

Die [einzelne HTML-Datei](https://github.com/Upgrade92/LunaEarth/raw/refs/heads/main/index.html) speichern oder das ZIP entpacken. Die Datei `index.html` in einem aktuellen Browser mit WebGL 2 öffnen. Die Grundkarte und die 3D-Engine sind eingebettet. Für zusätzliche Bild- und Höhenkacheln benötigt die App eine Internetverbindung. Bei aktivierter Ebene fragt sie die sichtbaren Kartenausschnitte bei NASA Moon Trek ab.

## Maßstab und Daten

Der Referenzradius beträgt 1.737,4 km. Die Messfunktion berechnet Großkreisstrecken. Die Rover-Simulation verwendet 1,62 m/s² Mondgravitation. Kleine Bodenwellen, Gestein und Staub sind prozedural erzeugt. Die Landefähren an den sechs tatsächlichen Apollo-Landeorten sind maßstäbliche Rekonstruktionen mit angenäherten Details.

- [NASA Moon Trek](https://trek.nasa.gov/moon/) · LROC und LOLA
- [NASA · Apollo-Landeorte](https://nssdc.gsfc.nasa.gov/planetary/lunar/lunar_sites.html)
- [Three.js](https://threejs.org/) · [Astronomy Engine](https://github.com/cosinekitty/astronomy)

Weitere Quellen und Lizenzhinweise stehen in der Anwendung und im HTML-Quelltext.
