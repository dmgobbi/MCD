# Estados iniciais de bola da Google DeepMind

Dados usados em [`../05_topspin_corrigido_mujoco.ipynb`](../05_topspin_corrigido_mujoco.ipynb).

| Arquivo | Conteúdo |
| --- | --- |
| `serves.json` | Cópia integral (2 704 estados de saque) |
| `rallies_amostra_500.json` | Amostra determinística de 500 dos 13 088 estados de rali (`gerar_amostra_rallies.py`, semente 0) |
| `gerar_amostra_rallies.py` | Regera a amostra a partir do `rallies.json` original |

- Origem: <https://github.com/google-deepmind/competitive_robot_table_tennis>,
  commit `54cf18e41a8f134d98ad38710001ed50aabb8ebc` (25/04/2025), arquivos
  `serves.json` e `rallies.json`.
- Licença dos dados: Creative Commons Attribution 4.0 (CC-BY 4.0),
  © 2025 Google LLC. O MJCF bola+mesa reaproveitado no notebook 05 vem de
  `ball_states_viz.ipynb` do mesmo repositório (Apache 2.0).
- Formato: `id`, posição `pos_*` (m), velocidade `vel_*` (m/s) e velocidade
  angular `w_vel_*` (rad/s), com origem no centro da mesa, `x` na largura,
  `y` no comprimento e `z` acima do tampo.
- Citação: D'Ambrosio, D. B. et al. *Achieving Human Level Competitive Robot
  Table Tennis*. IEEE ICRA 2025. arXiv:2408.03906.
