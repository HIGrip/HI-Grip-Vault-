---
name: refresh-chatcut
description: Werkt de ChatCut-projecten van HÏ Grip bij. Zet eigen ChatCut-projecten op de gedeelde Drive en zet alle projecten van de Drive (ook die van collega's) in ChatCut op deze computer; staat een project op beide plekken, dan wint de laatst gewijzigde versie. Gebruik bij "/refresh-chatcut", "ChatCut bijwerken", "ChatCut syncen", "zet mijn ChatCut-project op de Drive", "ik zie het project van mijn collega niet in ChatCut" of na het maken van een nieuw ChatCut-project.
user-invocable: true
---

# /refresh-chatcut

Doet hetzelfde als dubbelklikken op `ChatCut bijwerken.cmd` in de gedeelde map, zodat niemand dat handmatig hoeft te doen:
1. **Pushen:** ChatCut-projecten die alleen op deze computer staan, gaan naar de gedeelde Drive-map. Staat een project op beide plekken, dan wint de versie met de laatste wijziging. Is de lokale versie nieuwer, dan wordt de Drive bijgewerkt (de overschreven Drive-bestanden gaan eerst naar een backup).
2. **Pullen:** alle projecten uit de Drive-map komen in ChatCut op deze computer te staan (onder Projects).

Gedeelde map: `G:\Gedeelde drives\HÏ GRIP WORKSPACE\Tech & AI - HÏ Grip\ChatCut PROJECT - HÏ Grip`
De logica staat in `_scripts\` in die map (`bijwerken.ps1` roept `delen.ps1` en `koppelen.ps1` aan). Pas de scripts daar aan, niet in deze skill. Uitleg voor mensen: `LEESMIJ - zo werkt het.txt` in dezelfde map.

## Stappen

Werk op Windows met PowerShell. Meld kort wat je doet; vraag niets extra's tenzij een stap faalt.

1. **Map controleren.** Bestaat `G:\Gedeelde drives\HÏ GRIP WORKSPACE\Tech & AI - HÏ Grip\ChatCut PROJECT - HÏ Grip\_scripts\bijwerken.ps1`?
   - Nee en G: bestaat niet (bijvoorbeeld in een cloudsessie): zeg dat dit alleen werkt op een computer met Google Drive voor desktop en de gedeelde Drive als G:, en stop.
   - Nee maar G: bestaat wel: zeg dat de map "ChatCut PROJECT - HÏ Grip" ontbreekt of niet offline beschikbaar is, en stop.

2. **ChatCut sluiten.** ChatCut slaat automatisch op, maar meld het voordat je sluit. Als `Get-Process ChatCut` iets oplevert:
   ```powershell
   Get-Process ChatCut -ErrorAction SilentlyContinue | Where-Object { $_.MainWindowHandle -ne 0 } | ForEach-Object { [void]$_.CloseMainWindow() }
   Start-Sleep -Seconds 4
   Get-Process ChatCut -ErrorAction SilentlyContinue | Stop-Process -ErrorAction SilentlyContinue
   Start-Sleep -Seconds 2
   ```
   Controleer daarna dat er geen ChatCut-proces meer draait. Zo niet: stop en vraag de gebruiker ChatCut zelf af te sluiten (ook in het systeemvak).

3. **Bijwerken draaien.**
   ```powershell
   powershell -NoProfile -ExecutionPolicy Bypass -File "G:\Gedeelde drives\HÏ GRIP WORKSPACE\Tech & AI - HÏ Grip\ChatCut PROJECT - HÏ Grip\_scripts\bijwerken.ps1" -Test
   ```
   (`-Test` slaat alleen de interactieve "sluit ChatCut"-vraag over; ChatCut is in stap 2 al gesloten.) Grote projecten kunnen enkele minuten duren: geef een time-out van 10 minuten.

4. **Rapporteren** in gewone taal, kort:
   - Welke projecten gedeeld zijn (stap 1 van de uitvoer) en welke gekoppeld (stap 2).
   - Regels met **Op beide plekken**: zeg welke versie gewonnen heeft (lokaal of Drive) en, als de Drive is bijgewerkt, waar de oude Drive-bestanden bewaard zijn.
   - Regels met **Hersteld**: projecten die ChatCut kwijt was en nu weer naar de Drive wijzen.
   - Elke regel met **LET OP** letterlijk doorgeven: die bestanden staan alleen op deze computer en collega's zien ze niet. Advies: bestand op de gedeelde Drive zetten en opnieuw importeren in het project.
   - Fouten (bijv. "kopie onvolledig" of "Drive bijwerken mislukt") letterlijk doorgeven; niets zelf weggooien of overschrijven.

5. **ChatCut weer openen**:
   ```powershell
   Start-Process "$env:LOCALAPPDATA\Programs\ChatCut\ChatCut.exe"
   ```

6. **Automatische taak controleren.** De Windows-taak moet 2x per dag draaien (08:00 en 20:00) plus bij inloggen. Ontbreekt hij of heeft hij geen trigger om 20:00 (oude versie), installeer hem dan opnieuw (geen beheerdersrechten nodig) en meld dat in één zin:
   ```powershell
   $taak = Get-ScheduledTask -TaskName "HÏ Grip - ChatCut bijwerken" -ErrorAction SilentlyContinue
   if (-not $taak -or -not ($taak.Triggers | Where-Object { $_.StartBoundary -like '*T20:00*' })) {
       powershell -NoProfile -ExecutionPolicy Bypass -File "G:\Gedeelde drives\HÏ GRIP WORKSPACE\Tech & AI - HÏ Grip\ChatCut PROJECT - HÏ Grip\_scripts\installeer-dagelijks.ps1"
   }
   ```
   Die taak doet hetzelfde als deze skill. Staat ChatCut open, dan wacht hij op de achtergrond en begint zodra ChatCut sluit. Staat ChatCut langer dan een dag open, dan krijgt de gebruiker een Windows-melding om ChatCut opnieuw op te starten. Logboek: `%APPDATA%\ChatCut\refresh-chatcut.log` (handig als iemand vraagt of het automatisch bijwerken gelukt is; "Stand-by" betekent dat de taak op het sluiten van ChatCut wacht).

## Grenzen
- Nooit projectmappen op de Drive verwijderen of hernoemen; het script maakt zelf backups (`%APPDATA%\ChatCut\project-locations.json.backup-*`, `%APPDATA%\ChatCut\projects-gedeeld-backup`).
- Eén persoon tegelijk in een project. Werkt een collega op hetzelfde moment in een project, dan niets forceren.
