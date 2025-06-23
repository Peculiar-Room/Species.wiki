<div align="center">

|   <img src="images/game/renders/mob/treeper.png" width="512"/>    | 
|:-----------------------------------------------------------------:|
| <img src="images/game/custom/spawn_eggs/treeper.png" width="64"/> |

|         Attribute | Value                                                                                                                                                                            |
|------------------:|:---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|       **Version** | [<img src="images/game/upscaled_textures/item/advancements/v2.png" alt="Update Two" width="64" />](https://github.com/Peculiar-Room/Species/wiki/%28v2%29-Mobs-That-Time-Forgot) |
| **Health points** | `60` ( ![image](images/game/custom/heart_full.png) x `30` )                                                                                                                      |
|      **Behavior** | Passive                                                                                                                                                                          |
|        **Mob ID** | `species:treeper`                                                                                                                                                                |

</div>

Treepers are big lumbering pieces of lumber found in old growth spruce and pine forests. These wise ancient trees have been alive since the 
alphacene and while they might appear scary, they're just looking to have a good time.
Designed by [Ninni](https://github.com/Peculiar-Room/Species/wiki#development).

## Spawning
Treepers spawn naturally in groups of one in biomes tagged `#species:treeper_spawns`.

By default, `#species:treeper_spawns` only contains old growth spruce taiga and old growth pine taiga

Treepers only spawn on blocks tagged with `#species:treeper_spawnable_on` which by default contains coarse dirt, podzol and grass blocks


## Drops
Treepers do not drop any items or experience upon death.

### Striking
Uprooted treepers can be struck with axes, this has a cooldown of `2` to `7`
minutes and will spawn ancient pinecones from their canopy.

<div align="center">

|                                      Item                                       | Roll Chance | Quantity |
|:-------------------------------------------------------------------------------:|:------------|:---------|
| <img src=images/game/textures/item/ancient_pinecone.png> <br/> Ancient Pinecone | `100%`      | `1`-`4`  |

</div>

## Behavior
Treepers just slowly wander around aimlessly while looking at the player at all times.
They only move at night and despite their size they can still be leashed.

### Combat
Treepers can only be damaged in certain cases, such as:
- if the damage type is in the `#minecraft:is_fire` tag
- if the damage type is in the `#minecraft:is_lightning` tag
- if the damage type is in the `#minecraft:bypasses_invulnerability` tag
- if the entity dealing damage is a [quake](https://github.com/Peculiar-Room/Species/Quake)

### Planting & Uprooting
Treepers plant themselves during the day and uproot during the night.

Planted treepers cannot move and retreat their roots into the ground and their eyes into their trunk.
They can be stood on and blocks can be placed directly on them.

<div align="center">

<img src="images/game/renders/mob/treeper_sleep.png" width="256"/>

</div>

### Burning
Treepers can be right-clicked with any item from the `#species:burns_treeper` tag to burn them into place.
Burned treepers cannot uproot themselves. This can be reversed by right-clicking them with a water bucket.

By default `#species:burns_treeper` contains `#minecraft:creeper_igniters`, which contains flint and steel and fire charges.

## Advancements

<div align="center">

|                                   Icon                                    | Advancement              | In-game description                                                    |
|:-------------------------------------------------------------------------:|--------------------------|------------------------------------------------------------------------|
|     <img src="images/game/advancements/nerve_damage.png" width="64"/>     | Nerve Damage             | Burn a Treeper into place to prevent it from moving                    |
| <img src="images/game/advancements/i_speak_for_the_treepers.png" width="64"/> | I Speak for The Treepers | Plant down an Ancient Pinecone and Tame the Trooper that grows from it |

</div>
<div align="center">

## Related Features

|                                                                             Ancient Pinecone                                                                              |                                                                Trooper                                                                |
|:-------------------------------------------------------------------------------------------------------------------------------------------------------------------------:|:-------------------------------------------------------------------------------------------------------------------------------------:|
| [<img src="images/game/upscaled_textures/item/ancient_pinecone.png" alt="Ancient Pinecone" width="64" />](https://github.com/Peculiar-Room/Species/wiki/Ancient-Pinecone) | [<img src="images/game/renders/mob/trooper_4.png" alt="Trooper" width="100"/>](https://github.com/Peculiar-Room/Species/wiki/Trooper) |

</div>