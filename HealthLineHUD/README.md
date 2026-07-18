# HealthLineHUD — Texture Pack

Pack de Resource Pack **100% puro** (sem Behavior Pack, sem scripts) que adiciona **barra de HP com gradiente verde→amarelo→vermelho** acima da cabeça de **83 mobs vanilla + você mesma** no Minecraft Bedrock Edition 1.21+.

## 🎯 O que faz

- ✅ Mostra HP bar **acima da cabeça** de todos os mobs (zombie, creeper, porco, ender dragon, warden, etc)
- ✅ Gradiente: **verde (cheio) → amarelo (médio) → vermelho (baixo)**
- ✅ Funciona em **singleplayer e multiplayer** (servidor precisa ativar `texturepack-required=true`)
- ✅ **Sempre visível** (ou só quando HP < 100%, configurável)
- ✅ Tamanho da barra escala em tempo real com `q.health / q.max_health`
- ✅ 100% client-side — **server não precisa de nada**

## ⚠️ Limitação importante

Em servidor multiplayer, o vanilla do Bedrock **só sincroniza HP de mobs próximos** (não dos outros players por padrão, pra evitar exploits). Por isso:
- ✅ Funciona: HP de **todos os mobs** (até em PvE puro)
- ✅ Funciona: **sua própria HP** (você vê a sua)
- ❌ Não funciona por padrão: HP de **outros players** (depende do servidor permitir)

Se você controla o servidor, dá pra forçar com `texturepack-required=true` no `server.properties`.

## 📁 Como instalar

### Modo 1: Singleplayer
1. Copie o arquivo `HealthLineHUD.mcpack` para qualquer pasta
2. **Clique duas vezes** no arquivo `.mcpack`
3. Minecraft vai abrir e importar o pack automaticamente
4. Vá em **Settings → Global Resources → My Packs** → ative o `HealthLineHUD`
5. Entre no mundo → **HP bars aparecem!**

### Modo 2: Servidor multiplayer
1. Coloque a pasta `HealthLineHUD/` (não o `.mcpack`) em `resource_packs/` do servidor Bedrock
2. Edite `server.properties`:
   ```
   texturepack-required=true
   ```
3. (Opcional) Adicione em `world_resource_packs.json`:
   ```json
   [
     {"pack_id": "a1b2c3d4-e5f6-4789-a012-3456789abcde", "version": [1, 0, 0]}
   ]
   ```
4. Reinicie o servidor
5. Clientes baixam o pack automaticamente ao conectar

## 📂 Estrutura do pack

```
HealthLineHUD/
├── manifest.json                 # Identidade do pack (UUID, versão)
├── pack_icon.png                 # Ícone 256x256 (gerado por PIL)
├── languages.json                # Traduções (PT-BR + EN)
├── texts/en_US.lang              # Texto adicional
├── entity/                       # 84 client_entity.json
│   ├── player.entity.json        # Você mesma
│   ├── zombie.entity.json        # Zombie
│   ├── creeper.entity.json       # Creeper
│   ├── ender_dragon.entity.json  # Ender Dragon
│   ├── warden.entity.json        # Warden
│   └── ... (80+ outros)
├── models/entity/
│   └── hp_bar.geo.json           # Geometria da barra
├── textures/entity/
│   ├── hp_bar_bg.png             # Fundo da barra
│   ├── hp_bar_fill.png           # Gradiente verde→vermelho
│   ├── hp_bar_overlay.png        # Brilho no topo
│   ├── hp_numbers.png            # Atlas de números (0-9, %)
│   ├── hp_heart.png              # Ícone de coração
│   └── plate_bg.png              # Fundo da placa
├── textures/particle/
│   ├── spark.png                 # Partícula de spark
│   ├── impact.png                # Partícula de dano
│   └── heal.png                  # Partícula de cura
├── materials/
│   └── hp_bar.material           # Material transparente
├── render_controllers/
│   └── hp_bar.render_controllers.json  # Render da barra
└── animations/
    └── hp_bar.animations.json    # Escala baseada em HP
```

## 🎨 Como funciona (técnica)

1. **Cada `entity/<mob>.entity.json`** sobrescreve o `client_entity` vanilla do mob
2. Adiciona uma **geometry extra** (`geometry.hp_bar`) com 3 bones: `hp_bar_bg`, `hp_bar_fill`, `hp_bar_overlay`
3. **Render controller** `controller.render.hp_bar` renderiza essa geometry extra em cima do mob
4. **Molang query** `q.health / q.max_health` controla a escala X do bone `hp_bar_fill` (a barra "esvazia" conforme leva dano)
5. **Material custom** `hp_bar` usa `blend` com alpha pra ficar transparente
6. **Texturas com gradiente** pré-renderizadas em PNG

## 🛠️ Customização

Quer mudar o estilo? Edite:

- **Cores do gradiente** → `tools/gen_textures.py` (linha do `make_hp_bar_fill`)
- **Posição da barra** (altura acima da cabeça) → `models/entity/hp_bar.geo.json` (campo `origin` Y)
- **Tamanho da barra** → mesmo arquivo, `size` [X, Y, Z]
- **Adicionar/remover mobs** → `tools/gen_entities.py` (dict `MOBS`)
- **Velocidade de animação** → `animations/hp_bar.animations.json`

Depois de mudar, rode:
```bash
python3 tools/gen_textures.py
python3 tools/gen_entities.py
(cd HealthLineHUD && zip -r ../HealthLineHUD.mcpack .)
```

## 📊 Mobs suportados (84 total)

allay, armadillo, axolotl, bat, bee, blaze, bogged, breeze, camel, cat, cave_spider, chicken, cod, cow, creaking, creeper, dolphin, donkey, drowned, elder_guardian, ender_dragon, enderman, endermite, evoker, fox, frog, ghast, glow_squid, goat, guardian, hoglin, horse, husk, iron_golem, llama, magma_cube, mooshroom, mule, ocelot, panda, parrot, phantom, pig, piglin, piglin_brute, pillager, player, polar_bear, pufferfish, rabbit, ravager, salmon, sheep, shulker, silverfish, skeleton, skeleton_horse, slime, sniffer, snow_golem, spider, squid, stray, strider, tadpole, trader_llama, tropicalfish, turtle, vex, villager, villager_v2, vindicator, wandering_trader, warden, witch, wither, wither_skeleton, wolf, zoglin, zombie, zombie_horse, zombie_pigman, zombie_villager, zombie_villager_v2

## 🐛 Problemas comuns

**HP bar não aparece:**
- Certifique que o pack está **ativo** (não só instalado)
- Verifique que `q.is_alive` é `true` (mobs mortos não mostram)
- Abra o menu `F3` e veja se tem erro no log de resource pack

**HP bar aparece no lugar errado:**
- Edite o campo `origin` Y em `models/entity/hp_bar.geo.json` (aumente pra subir a barra)

**HP dos outros players não aparece em server:**
- Limit do vanilla. Você controla o server? Adicione um behavior pack com `scoreboard` que force sync.

**Pack dá erro ao importar:**
- Verifique se o Minecraft está atualizado (mínimo 1.21.0)
- Tente extrair o `.mcpack` e copiar a pasta pra `com.mojang/resource_packs/`

## 📜 Licença

Pack criado para o servidor **Health_Line** (Minecraft Bedrock).
Texturas geradas via Python + Pillow.
Livre pra usar e modificar.

---

**Versão:** 1.0.0 | **Minecraft:** Bedrock 1.21+ (testado em 1.26.30) | **Tipo:** Resource Pack puro
