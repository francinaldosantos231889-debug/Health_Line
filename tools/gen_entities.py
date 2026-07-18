"""
Gera client_entity.json pra TODOS os mobs vanilla do Bedrock.
Baseado no zombie.entity.json que já testamos.
Cada mob sobrescreve o client_entity e adiciona hp_bar geometry/material/texture.
"""
import os
import json

ENT_DIR = "/home/user/Bedrock-Server/HealthLineHUD/entity"
os.makedirs(ENT_DIR, exist_ok=True)

# Lista de mobs vanilla do Bedrock 1.21+ (extraída do wiki.bedrock.dev/entities/runtime-identifier)
# Só mobs com vida (excluindo items, projéteis, vehicles)
MOBS = {
    "allay": "allay",
    "armadillo": "armadillo",
    "axolotl": "axolotl",
    "bat": "bat",
    "bee": "bee",
    "blaze": "blaze",
    "bogged": "bogged",
    "breeze": "breeze",
    "camel": "camel",
    "cat": "cat",
    "cave_spider": "cave_spider",
    "chicken": "chicken",
    "cod": "cod",
    "cow": "cow",
    "creaking": "creaking",
    "creeper": "creeper",
    "dolphin": "dolphin",
    "donkey": "donkey",
    "drowned": "drowned",
    "elder_guardian": "elder_guardian",
    "ender_dragon": "ender_dragon",
    "enderman": "enderman",
    "endermite": "endermite",
    "evocation_illager": "evoker",
    "fox": "fox",
    "frog": "frog",
    "ghast": "ghast",
    "glow_squid": "glow_squid",
    "goat": "goat",
    "guardian": "guardian",
    "hoglin": "hoglin",
    "horse": "horse",
    "husk": "husk",
    "iron_golem": "iron_golem",
    "llama": "llama",
    "magma_cube": "magma_cube",
    "mooshroom": "mooshroom",
    "mule": "mule",
    "ocelot": "ocelot",
    "panda": "panda",
    "parrot": "parrot",
    "phantom": "phantom",
    "pig": "pig",
    "piglin": "piglin",
    "piglin_brute": "piglin_brute",
    "pillager": "pillager",
    "polar_bear": "polar_bear",
    "pufferfish": "pufferfish",
    "rabbit": "rabbit",
    "ravager": "ravager",
    "salmon": "salmon",
    "sheep": "sheep",
    "shulker": "shulker",
    "silverfish": "silverfish",
    "skeleton": "skeleton",
    "skeleton_horse": "skeleton_horse",
    "slime": "slime",
    "sniffer": "sniffer",
    "snow_golem": "snow_golem",
    "spider": "spider",
    "squid": "squid",
    "stray": "stray",
    "strider": "strider",
    "tadpole": "tadpole",
    "trader_llama": "trader_llama",
    "tropicalfish": "tropicalfish",
    "turtle": "turtle",
    "vex": "vex",
    "villager": "villager",
    "villager_v2": "villager_v2",
    "vindicator": "vindicator",
    "wandering_trader": "wandering_trader",
    "warden": "warden",
    "witch": "witch",
    "wither": "wither",
    "wither_skeleton": "wither_skeleton",
    "wolf": "wolf",
    "zoglin": "zoglin",
    "zombie": "zombie",
    "zombie_horse": "zombie_horse",
    "zombie_pigman": "zombie_pigman",
    "zombie_villager": "zombie_villager",
    "zombie_villager_v2": "zombie_villager_v2",
}

# Mobs com geometry especial (precisam de geo customizada ao invés da humanoid genérica)
QUADRUPED = {"cow", "pig", "sheep", "wolf", "horse", "donkey", "mule", "ocelot", "llama",
             "mooshroom", "polar_bear", "rabbit", "fox", "skeleton_horse", "zombie_horse",
             "goat", "camel", "trader_llama", "sniffer", "armadillo", "hoglin", "strider"}
AQUATIC = {"squid", "glow_squid", "dolphin", "cod", "salmon", "pufferfish", "tropicalfish", "tadpole"}
FLYING_SMALL = {"bat", "parrot", "bee", "allay"}
SPECIAL = {"enderman", "creeper", "spider", "cave_spider", "phantom", "ravager", "iron_golem",
           "snow_golem", "witch", "wither", "ender_dragon", "warden", "shulker", "ghast",
           "blaze", "magma_cube", "slime", "guardian", "elder_guardian", "vex", "evoker",
           "vindicator", "pillager", "piglin", "piglin_brute", "bogged", "breeze", "creaking",
           "turtle", "frog", "axolotl", "wandering_trader", "strider", "hoglin", "zoglin"}

def get_geometry(mob_id):
    """Retorna o identifier de geometry que o vanilla usa pra cada mob"""
    if mob_id in QUADRUPED:
        return "geometry.quadruped"
    if mob_id in AQUATIC:
        return "geometry.squid" if "squid" in mob_id else "geometry.aquatic"
    if mob_id in FLYING_SMALL:
        return "geometry.bat" if mob_id == "bat" else "geometry.flying_small"
    if mob_id == "enderman":
        return "geometry.enderman"
    if mob_id == "creeper":
        return "geometry.creeper"
    if mob_id in {"spider", "cave_spider"}:
        return "geometry.spider"
    if mob_id == "phantom":
        return "geometry.phantom"
    if mob_id == "ravager":
        return "geometry.ravager"
    if mob_id in {"iron_golem", "snow_golem"}:
        return "geometry." + mob_id
    if mob_id == "witch":
        return "geometry.witch"
    if mob_id == "wither":
        return "geometry.wither"
    if mob_id == "ender_dragon":
        return "geometry.ender_dragon"
    if mob_id == "warden":
        return "geometry.warden"
    if mob_id == "shulker":
        return "geometry.shulker"
    if mob_id in {"ghast", "blaze", "magma_cube", "slime"}:
        return f"geometry.{mob_id.replace('_', '')}"
    if mob_id in {"guardian", "elder_guardian"}:
        return "geometry.guardian"
    if mob_id in {"vex", "evoker", "vindicator", "pillager", "piglin", "piglin_brute", "bogged"}:
        return "geometry.humanoid.custom"
    if mob_id == "breeze":
        return "geometry.breeze"
    if mob_id == "creaking":
        return "geometry.creaking"
    if mob_id in {"turtle", "frog"}:
        return f"geometry.{mob_id}"
    if mob_id == "axolotl":
        return "geometry.axolotl"
    if mob_id == "wandering_trader":
        return "geometry.humanoid.custom"
    if mob_id == "strider":
        return "geometry.strider"
    if mob_id in {"hoglin", "zoglin"}:
        return f"geometry.{mob_id}"
    # Default: humanoid
    return "geometry.humanoid.custom"

# Template base (igual ao zombie que já testamos)
TEMPLATE = {
    "format_version": "1.10.0",
    "minecraft:client_entity": {
        "description": {
            "identifier": "",  # será preenchido
            "min_engine_version": "1.8.0",
            "materials": {
                "default": "",  # será preenchido
                "hp_bar": "hp_bar"
            },
            "textures": {
                "default": "",  # será preenchido
                "hp_bar_bg": "textures/entity/hp_bar_bg",
                "hp_bar_fill": "textures/entity/hp_bar_fill",
                "hp_bar_overlay": "textures/entity/hp_bar_overlay"
            },
            "geometry": {
                "default": "",  # será preenchido
                "hp_bar": "geometry.hp_bar"
            },
            "animations": {
                "hp_bar_anim": "animation.hp_bar.health_scale"
            },
            "scripts": {
                "pre_animation": [
                    "v.health_ratio = (q.health / q.max_health) < 0 ? 0 : (q.health / q.max_health);",
                    "v.is_hurt = q.health < q.max_health;"
                ],
                "animate": [
                    { "hp_bar_anim": "1.0" }
                ]
            },
            "render_controllers": [
                {
                    "controller.render.hp_bar": "q.is_alive && !q.is_in_ui"
                }
            ],
            "enable_attachables": True
        }
    }
}

count = 0
for mob_id, mob_name in MOBS.items():
    entity = json.loads(json.dumps(TEMPLATE))  # deep copy
    desc = entity["minecraft:client_entity"]["description"]
    desc["identifier"] = f"minecraft:{mob_id}"
    desc["materials"]["default"] = mob_id
    desc["textures"]["default"] = f"textures/entity/{mob_name}"
    desc["geometry"]["default"] = get_geometry(mob_id)

    path = f"{ENT_DIR}/{mob_id}.entity.json"
    with open(path, "w") as f:
        json.dump(entity, f, indent=2)
    count += 1

print(f"✅ {count} client_entity.json gerados em {ENT_DIR}")
print(f"   Mobs: {', '.join(sorted(MOBS.keys()))}")
