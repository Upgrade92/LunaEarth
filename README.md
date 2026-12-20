# LUNA EARTH · Rover Edition

[Im Browser starten](https://upgrade92.github.io/LunaEarth/) · [Offline-Version herunterladen](https://github.com/Upgrade92/LunaEarth/raw/refs/heads/main/LUNA-EARTH-Rover.zip)

Erkunde den Mond im Orbit, lande zu Fuß oder fahre mit dem Lunar Rover über die Oberfläche. Suche nach **Apollo 11** und wähle **Eagle vor Ort ansehen**, um direkt an der Landefähre zu starten. Mit **Landetag** und **Heute** wechselst du zwischen der kompletten Fähre und der verbliebenen Landestufe.

## Bedienung

| Eingabe | Funktion |
| --- | --- |
| Ziehen, Mausrad | Globus drehen und zoomen |
| Rechtsklick und ziehen | Blick neigen |
| Astronaut oder Rover | Am Blickziel landen oder losfahren |
| W A S D oder Pfeiltasten | Gehen oder fahren |
| Leertaste | Zu Fuß springen, im Rover bremsen |
| E | Einsteigen oder im Stand aussteigen |
| C | Fahrersitz und Außenansicht wechseln |
| Esc | Zurück in den Orbit |

## Lokal starten

Das ZIP entpacken und die enthaltene `index.html` in einem aktuellen Browser mit WebGL 2 öffnen. Die Grundkarte und die 3D-Engine sind eingebettet. Für zusätzliche Bild- und Höhenkacheln benötigt die App eine Internetverbindung. Bei aktivierter Ebene fragt sie die sichtbaren Kartenausschnitte bei NASA Moon Trek ab.

## Maßstab und Daten

Der Referenzradius beträgt 1.737,4 km. Die Messfunktion berechnet Großkreisstrecken. Die Rover-Simulation verwendet 1,62 m/s² Mondgravitation. Kleine Bodenwellen, Gestein und Staub sind prozedural erzeugt. Die Landefähren an den sechs tatsächlichen Apollo-Landeorten sind maßstäbliche Rekonstruktionen mit angenäherten Details.

- [NASA Moon Trek](https://trek.nasa.gov/moon/) · LROC und LOLA
- [NASA · Apollo-Landeorte](https://nssdc.gsfc.nasa.gov/planetary/lunar/lunar_sites.html)
- [Three.js](https://threejs.org/) · [Astronomy Engine](https://github.com/cosinekitty/astronomy)

Weitere Quellen und Lizenzhinweise stehen in der Anwendung und im HTML-Quelltext.
