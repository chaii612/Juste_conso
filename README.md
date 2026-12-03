
# La Juste Conso contre l'IA

## Comment lancer le jeu

1. Place-toi dans le dossier du projet depuis ton terminal :
   
2. Vérifie que les bibliothèques nécessaires sont installées :
   ```bash
   pip install pandas matplotlib scikit-learn
   ```
3. Lance le jeu en Python :
   ```bash
   python game.py
   ```
   *Ou ouvre le notebook dans VS Code / Jupyter si tu souhaites relancer l'exploration et l'entraînement pas à pas.*


## Ce que nous avons compris d'une IA

Apprendre, pour une IA, c'est trouver les bons réglages d'une formule à partir d'exemples connus pour se tromper le moins possible.

Elle teste des paramètres, mesure l'écart entre ses prédictions et la réalité, puis ajuste ses réglages pour réduire l'erreur.

Plus on teste de combinaisons finement, plus le modèle devient précis, mais plus le temps de calcul augmente.

Pour vérifier qu'elle est vraiment utile, on compare son erreur sur de nouvelles données à une prédiction toute simple comme la moyenne.

Une IA reste toutefois limitée à ce qu'elle a appris et peut mal estimer des cas atypiques ou hors de ses données.