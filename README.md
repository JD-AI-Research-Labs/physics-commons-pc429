# PC-429 · Wie viele Frequenzen dieselbe optische Bauhöhe nutzen können

**Mehrere vorgegebene Frequenzen erzwingen keinen allgemeinen Aufschlag auf die räumliche Kanalzahl.** Ob ein optisches Gerät trotzdem dicker sein muss, hängt davon ab, welche Materialien erlaubt sind und an welchen Flächen die gewünschten Phasen gemessen werden. Für zwei konkrete Geräteklassen lässt sich das mathematisch entscheiden.

| Was festgelegt ist | Welche Grenze folgt |
|---|---|
| Ein räumlicher Schnitt mit frei wählbaren passiven lokalen Filtern | Für eine vorgeschriebene Übertragung in einer Richtung ist das Maximum der einzelnen Matrixränge die exakt nötige Kanalzahl. Die Rangsumme über die Frequenzen kann beliebig zu groß sein. Für vollständige Mehrport-Netze muss außerdem feststehen, welche Kanäle in welche Richtung nutzbar sind. [Beweis](channels.md) |
| Ein fester Bauraum mit festen äußeren Messflächen. Jeder Ort darf eine eigene passive, kausale Materialantwort innerhalb des vorgegebenen Brechungsindexbereichs haben. | Wenn jede Frequenz einzeln in diesem Bauraum realisierbar ist, können alle gemeinsam dort realisiert werden. Der Beweis konstruiert ein einziges Material, das an jeder Frequenz das gesamte zugehörige Maxwell-Feldproblem reproduziert. Bei ineinander enthaltenen Bauräumen ist die gemeinsame Mindestgröße deshalb genau das Maximum der echten Einzelminima. [Beweis bis zur Kontrastgrenze](material.md) · [zweite Konstruktion und Filmbeispiel](dispersion.md) |
| Ein frequenzunabhängiges, räumlich frei geschichtetes Dielektrikum mit Index zwischen 1 und 2. Gemessen wird nur der reflektierte Anteil. | Für die Wellenzahlen 1 und 202/201 genügt einzeln jeweils eine Dicke von höchstens 0,78540 in der gewählten Längeneinheit. Jede gemeinsame Schicht braucht mindestens 1,96087. Der Nachweis gilt sogar bei frei gewählter Phase der Reflexion. [Übertragungsrechnung](reflection.md) |
| Zwei vollständige, phasenempfindliche Streumatrizen, deren Referenzebenen direkt auf beiden Schichtflächen liegen. | Für die Wellenzahlen 1 und 7/5 sowie Index zwischen 1 und 2 ist die kleinste gemeinsame Dicke exakt 7/3-mal so groß wie das größere Einzelminimum. Das gilt auch für Materialdispersion unter den angegebenen Indexgrenzen an den Probenfrequenzen. Eine homogene Schicht erreicht die Grenze. [Exakter Beweis und Fehlertoleranz](stratified.md) |

Die Zahl der räumlichen Kanäle und die Bauhöhe sind unterschiedliche Größen. Bei einem bestimmten Gerät setzt die Umrechnung von Kanalzahl in Höhe oder Querschnitt die im Aufgabentext genannte maximale Zahl von Wellenleitermoden voraus. Das Ergebnis zur frei wählbaren Dispersion betrifft endlich viele einzelne Frequenzen. Ein vorgegebener realer Materialkatalog, eine vorgeschriebene Bandbreite oder eine Mindestlinienbreite schränken die Herstellungsmöglichkeiten weiter ein.

## Quellen und Stand

Die Roadmap stellt die Frage nach einer Erweiterung der überlappenden Nichtlokalität auf mehrere Frequenzen. Miller leitet die räumliche Kanalzählung für eine Frequenz her. Shim, Kuang, Lin und Miller haben bereits numerische Schranken für die Reflexion gemeinsamer binärer Schichtstrukturen veröffentlicht. Hier hinzu kommen die exakten Interpolations- und Dickenbeweise mit getrennt ausgewiesenen Materialklassen. [Offizielle Aufgabe](https://openrsi.foundation/openrsi-physics/#commons/p/PC-429) · [Roadmap, Abschnitt 34](https://arxiv.org/html/2503.00519) · [Miller](https://doi.org/10.1126/science.ade3395) · [Shim et al.](https://doi.org/10.1515/nanoph-2023-0630)

## Reproduktion

Vom Projektordner aus lassen sich die fünf Prüfungen mit der Python-Standardbibliothek ausführen. Die analytischen Beweise decken die kontinuierlichen Frequenz- und Materialbereiche ab. Die Programme prüfen die numerischen Beispiele, Grenzwerte und Matrixformeln.

~~~sh
python3 -I verify_channels.py
python3 -I verify_material.py
python3 -I verify_dispersion.py
python3 -I verify_reflection.py
python3 -I verify_stratified.py
~~~

[Netzwerk-Ausgabe](channels_output.txt) · [Materialgrenze](material_output.txt) · [Dielektrischer Film](dispersion_output.txt) · [Reflexionsschranke](reflection_output.txt) · [Exakte Schichtdicke](stratified_output.txt) · [Arbeitsprotokoll](log.md)

Physics Commons führt [Beitrag #115](https://github.com/OpenRSI-Foundation/physics-commons/issues/115) am 23. Dezember 2026 mit dem Status **AI-checked**. Für einen abgegrenzten Teil der Aufgabe gibt es inzwischen ein Prüfprogramm. Der Status bezieht sich auf die eingereichte Fassung.
