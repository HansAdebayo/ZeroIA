# 20/01/2026
Kubernetes fournit un Framework qui permet d'executer des 

### C'est quoi un système monolithique ?
Une architecture monolithique est un modèle de développement logiciel traditionnel qui utilise une base de code unique pour exécuter plusieurs fonctions métier. Tous les composants logiciels d'un système monolithique sont interdépendants en raison des mécanismes d'échange de données au sein du système.

**Un cluster** Kubernetes se compose d'un plan de contrôle plus un ensemble de machines de travail, appelées **nœuds** cela exécute des applications conteneurisées. Chaque cluster a besoin d'au moins un nœud de travail pour exécuter des **Pod**.

Le ou les nœuds travailleurs hébergent les **Pod** qui sont les composants de la charge de travail de l'application. Le plan de contrôle gère les nœuds travailleurs et les Pods dans le cluster. En production environnements, le plan de contrôle traverse généralement plusieurs ordinateurs et un cluster exécute généralement plusieurs nœuds, offrant une tolérance aux pannes et une haute disponibilité.

