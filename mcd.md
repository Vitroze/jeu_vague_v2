

# Symbole
*Markdown généré par google ai*
| Syntaxe Mermaid | Côté CLIENT | Côté COMMANDE | Signification métier concrète |
| :--- | :---: | :---: | :--- |
| `CLIENT \|\|--\|\| COMMANDE` | 1 et 1 seul | 1 et 1 seul | Un client a **1 seule** commande. Une commande appartient à **1 seul** client. |
| `CLIENT \|\|--o\| COMMANDE` | 1 et 1 seul | 0 ou 1 | Un client a **0 ou 1** commande. Une commande appartient à **1 seul** client. |
| `CLIENT \|o--\|\| COMMANDE` | 0 ou 1 | 1 et 1 seul | Un client a **1 seule** commande. Une commande a **0 ou 1** client (achat invité possible). |
| `CLIENT \|o--o\| COMMANDE` | 0 ou 1 | 0 ou 1 | Un client a **0 ou 1** commande. Une commande a **0 ou 1** client. |
| `CLIENT \|\|--\|{ COMMANDE` | 1 et 1 seul | 1 ou plusieurs | Un client a **au moins 1** commande. Une commande appartient à **1 seul** client. |
| `CLIENT \|\|--o{ COMMANDE` | 1 et 1 seul | 0 ou plusieurs | Un client a **0 ou plusieurs** commandes. Une commande appartient à **1 seul** client. *(Cas classique)* |
| `CLIENT \|o--\|{ COMMANDE` | 0 ou 1 | 1 ou plusieurs | Un client a **au moins 1** commande. Une commande a **0 ou 1** client. |
| `CLIENT \|o--o{ COMMANDE` | 0 ou 1 | 0 ou plusieurs | Un client a **0 ou plusieurs** commandes. Une commande a **0 ou 1** client. |
| `CLIENT }\|--\|{ COMMANDE` | 1 ou plusieurs | 1 ou plusieurs | Un client a **1 ou plusieurs** commandes. Une commande est partagée par **1 ou plusieurs** clients. |
| `CLIENT }o--o{ COMMANDE` | 0 ou plusieurs | 0 ou plusieurs | Un client a **0 ou plusieurs** commandes. Une commande est partagée par **0 ou plusieurs** clients. |
| `CLIENT }\|--o{ COMMANDE` | 1 ou plusieurs | 0 ou plusieurs | Un client a **0 ou plusieurs** commandes. Une commande est partagée par **1 ou plusieurs** clients. |
