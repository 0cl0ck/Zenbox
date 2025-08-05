# Guide de Configuration Claude Code pour Zenbox

## 1. Installation de Super Claude (Optionnel)

Super Claude ajoute des commandes utiles comme `/workflow`, `/build`, et `/troubleshoot`.

### Installation avec UV (Recommandé)
```bash
# Si UV n'est pas installé
pip install uv

# Dans le dossier Zenbox
uv init
uv add superclaude
uv run python -m superclaude install
```

### Installation avec pip
```bash
pip install superclaude
python -m superclaude install
```

## 2. Configuration des Alias (Optionnel)

Pour utiliser des modèles alternatifs moins chers :

### Windows (PowerShell)
Ajoutez à votre profil PowerShell (`$PROFILE`) :
```powershell
# Kimi K2 (80% moins cher)
$env:KIMI_API_KEY = "your-api-key-here"
function kimi {
    $env:ANTHROPIC_BASE_URL = "https://api.moonshot.cn"
    $env:ANTHROPIC_API_KEY = $env:KIMI_API_KEY
    claude @args
}

# Maintenir le répertoire courant
$env:CLAUDE_BASH_MAINTAIN_CWD = "1"
```

## 3. Structure du Projet

```
Zenbox/
├── .claude/
│   ├── claude.json        # Config MCP (Context7, Shadcn)
│   ├── config.json        # Hooks et permissions
│   ├── agents/           # Agents spécialisés
│   │   ├── zenbox-developer.md
│   │   ├── payment-specialist.md
│   │   ├── security-compliance.md
│   │   └── performance-optimizer.md
│   ├── commands/         # Commandes personnalisées
│   │   ├── setup-zenbox.md
│   │   ├── create-feature.md
│   │   ├── rgpd-audit.md
│   │   ├── test-payment.md
│   │   └── deploy-check.md
│   ├── hooks/           # Scripts automatiques
│   │   ├── type_check.py
│   │   ├── rgpd_check.py
│   │   └── pre_edit_check.py
│   └── tasks/          # Plans de tâches
├── CLAUDE.md           # Documentation projet
└── cdc.md             # Cahier des charges
```

## 4. Commandes Utiles

### Commandes de Base
- `/init` - Analyser et initialiser le projet
- `/agent [nom]` - Utiliser un agent spécialisé
- `/[commande]` - Exécuter une commande personnalisée

### Commandes Zenbox
- `/setup-zenbox` - Initialiser l'environnement de développement
- `/create-feature [nom]` - Créer une nouvelle fonctionnalité
- `/rgpd-audit` - Audit de conformité RGPD
- `/test-payment` - Tester l'intégration Stripe
- `/deploy-check` - Vérifications pré-déploiement

### Gestion des Conversations
- `/resume` - Reprendre une conversation précédente
- `/export` - Exporter la conversation
- `Double ESC` - Revenir en arrière
- `Shift+Tab` (2x) - Mode planification

### Raccourcis Mémoire
- `#` - Sauvegarder dans la mémoire du projet
- `!` - Exécuter des commandes terminal

## 5. Workflow Recommandé

1. **Planification** : Toujours commencer en mode plan (Shift+Tab 2x)
2. **Documentation** : Écrire le plan dans `.claude/tasks/`
3. **Validation** : Obtenir l'approbation avant l'implémentation
4. **Implémentation** : Utiliser les agents spécialisés selon le domaine
5. **Vérification** : Les hooks automatiques vérifient TypeScript et RGPD
6. **Tests** : Utiliser `/test-payment` pour les flux critiques

## 6. Hooks Actifs

- **Type Check** : Vérifie automatiquement TypeScript après édition
- **RGPD Check** : Détecte les violations potentielles de confidentialité
- **Pre-Edit** : Avertit lors de modifications de fichiers critiques
- **Notifications** : Signal sonore à la fin des tâches

## 7. Dépannage

### Erreur "git-bash required"
Sur Windows, installez Git for Windows : https://git-scm.com/downloads/win

### Hooks Python ne fonctionnent pas
Assurez-vous que Python est dans votre PATH et que les scripts ont les permissions d'exécution.

### MCP servers non disponibles
Vérifiez la connexion internet et que les URLs dans `.claude/claude.json` sont accessibles.

## 8. Prochaines Étapes

1. Installer les dépendances Python pour les hooks :
   ```bash
   pip install requests
   ```

2. Tester la configuration :
   ```bash
   claude /setup-zenbox
   ```

3. Commencer le développement avec :
   ```bash
   claude /create-feature reservation-tunnel
   ```