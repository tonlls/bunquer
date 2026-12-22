# Ràdio Búnquer

Web app per escoltar l'arxiu complet d'*El Búnquer* (Catalunya Ràdio, 2020–2025): 907 episodis originals (sense les recopilacions "Millors moments"), molts més que els 350 del feed oficial del podcast.

- Cerca, filtres per temporada, "Continua escoltant" i episodi aleatori.
- Descàrrega d'episodis per escoltar-los sense connexió (es desen només al dispositiu).
- Episodis separats en "La història" i "La Neus" (part de les temporades 3 a 5): botons per saltar a cada part i filtre per escoltar-ne només una. Els talls són a `sections.json` (id → segon on comença la part de la Neus).
- L'àudio surt directament dels servidors de 3Cat; aquest repositori no allotja cap àudio.

**Instal·lar a l'iPhone:** obre la pàgina amb Safari → Compartir → "Afegeix a la pantalla d'inici".

La llista d'episodis (`episodes.json`) es genera amb `python fetch_episodes.py` a partir de l'API pública de 3Cat.

Projecte personal sense afiliació amb 3Cat ni Catalunya Ràdio.
