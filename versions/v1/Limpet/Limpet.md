<div align="center">

|               <img src="images/game/renders/mob/limpet.gif" width="512"/>                | 
|:----------------------------------------------------------------------------------------:|
|             <img src="images/game/custom/spawn_eggs/limpet.png" width="64"/>             |

| Attribute    | Value                                                                                                                                                                                                                            |
| --------: |:---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|       **Version** | [<img src="images/game/upscaled_textures/item/advancements/v1.png" alt="Update One" width="64" />](https://github.com/Peculiar-Room/Species/wiki/%28v1%29-Release)                                                               |
| **Health points** | `10` ( ![image](images/game/custom/heart_full.png)![image](images/game/custom/heart_full.png)![image](images/game/custom/heart_full.png)![image](images/game/custom/heart_full.png)![image](images/game/custom/heart_full.png) ) |
| **Behavior** | Passive                                                                                                                                                                                                                          |
| **Mob ID** | `species:limpet`                                                                                                                                                                                                                 |

</div>

* Uranium and Spinel limpets are only present from version 3.0 onwards, same thing for the datapack system to implement new variants and other tweaks.

Limpets are a shy mollusk found all across the overworld. Their unique shells can occasionally have minerals on them. The type of mineral depends on the limpet's environment. These minerals can be extracted, but not before chasing the limpet down. Designed by [GLaDOS edition](https://github.com/Peculiar-Room/Species/wiki#development). 

## Spawning

Limpets spawn naturally on stone, granite, diorite, andesite, tuff, and deepslate. They can spawn in all the biomes listed in the `#limpet_spawns` tag except biomes in the `#species:without_limpet_spawns` tag. 
They require a light level of `0`, and a skylight of `0` in order to spawn.

Limpet type depends on various spawning conditions. 

<div align="center">

| Limpet Type                                                     | Y-Level                                                                                                   | Biome                                                                                                                                                                                                           |                             Spawn Weight                             | Mod Exclusive                                                                              |
|:----------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|:--------------------------------------------------------------------:|--------------------------------------------------------------------------------------------|
| ![image](images/game/custom/limpet_ores/emerald.png) Emerald    | Above `64` <br /> `30` to `64` <br />  `16` to `30` <br /> `16` to `30`                                   | [`#minecraft:is_mountain`](https://minecraft.wiki/w/Tag)<br/>[`#minecraft:is_mountain`](https://minecraft.wiki/w/Tag)<br/>[`#minecraft:is_mountain`](https://minecraft.wiki/w/Tag)<br /> ANY                    |               `80`<br />`30`<br />`20`<br />`5`<br />                | No                                                                                         |
| ![image](images/game/custom/limpet_ores/coal.png) Coal          | Above `64` <br /> `30` to `64` <br />  `16` to `30` <br /> Above `30`<br /> `16` to `30`<br /> Below `16` | [`#minecraft:is_mountain`](https://minecraft.wiki/w/Tag)<br/>[`#minecraft:is_mountain`](https://minecraft.wiki/w/Tag)<br/>[`#minecraft:is_mountain`](https://minecraft.wiki/w/Tag)<br /> ANY<br /> ANY<br /> ANY | `20` <br /> `50` <br /> `60` <br />`80` <br />`65` <br />`45` <br /> | No                                                                                         |
| ![image](images/game/custom/limpet_ores/lapis.png) Lapis Lazuli | `30` to `64` <br />  `16` to `30` <br />Above `30` <br /> `16` to `30`<br /> Below `16`                   | [`#minecraft:is_mountain`](https://minecraft.wiki/w/Tag)<br/>[`#minecraft:is_mountain`](https://minecraft.wiki/w/Tag)<br/>ANY<br />ANY<br />ANY<br />                                                           |         `20` <br /> `10` <br /> `20` <br /> `20` <br /> `20`         | No                                                                                         |
| ![image](images/game/custom/limpet_ores/amethyst.png) Amethyst  | `16` to `30`                                                                                              | ANY                                                                                                                                                                                                             |                                 `10`                                 | No                                                                                         |
| ![image](images/game/custom/limpet_ores/diamond.png) Diamond    | Below `16`                                                                                                | ANY                                                                                                                                                                                                             |                                 `35`                                 | No                                                                                         |
| ![image](images/game/custom/limpet_ores/spinel.png) Spinel      | `-32` to `64`                                                                                             | ANY                                                                                                                                                                                                             |                                 `50`                                 | Yes, ([Caverns & Chasms](https://www.curseforge.com/minecraft/mc-mods/caverns-and-chasms)) |
| ![image](images/game/custom/limpet_ores/uranium.png) Uranium    | ANY                                                                                                       | `alexscaves:toxic_caves`                                                                                                                                                                                        |                                 `10`                                 | Yes,  ([Alex's Caves](https://www.curseforge.com/minecraft/mc-mods/alexs-caves))           |

</div>

`#species:limpet_spawns` by default comprehends all the overworld biomes and toxic caves from Alex's Caves.

`#species:without_limpet_spawns` by default only comprehends the deep dark.

`#minecraft:is_mountain` refers to the meadow, frozen peaks, jagged peaks, stony peaks, snowy slopes and cherry grove.

## Drops
### On Death
- `0`-`5` experience points when killed by a player or tamed wolf. Only a limpet that has lost its shell can be killed.
### When Mined
Limpets with minerals on them need to be struck with the appropriate 3 tool times 
in order to extract them.
Fortune affects the amount of items dropped.

The appropriate tool depends on the ore block specified in the limpet ore data file.

<div align="center">

| Item                                                               | Quantity  (Default) | Quantity (Fortune I) | Quantity (Fortune II) | Quantity (Fortune III) | Tool                                                                   
|:-------------------------------------------------------------------|:--------------------|:---------------------|:----------------------|:-----------------------|:-----------------------------------------------------------------------|
| ![image](images/game/custom/vanilla/emerald.png) Emerald           | `4` to `8`          | `5` to `9`           | `5` to `10`           | `6` to `12`            | ![image](images/game/custom/vanilla/iron_pickaxe.png) Iron or higher   |
| ![image](images/game/custom/vanilla/coal.png) Coal                 | `12` to `24`        | `14` to `28`         | `16` to `31`          | `17` to `35`           | ![image](images/game/custom/vanilla/wooden_pickaxe.png) Wood or higher |
| ![image](images/game/custom/vanilla/lapis_lazuli.png) Lapis Lazuli | `8` to `16`         | `9` to `18`          | `10` to `21`          | `12` to `23`           | ![image](images/game/custom/vanilla/wooden_pickaxe.png) Wood or higher |
| ![image](images/game/custom/vanilla/amethyst_shard.png) Amethyst   | `4` to `8`          | `5` to `9`           | `5` to `10`           | `6` to `12`            | ![image](images/game/custom/vanilla/wooden_pickaxe.png) Wood or higher |
| ![image](images/game/custom/vanilla/diamond.png) Diamond           | `3` to `6`          | `3` to `7`           | `4` to `8`            | `4` to `9`             | ![image](images/game/custom/vanilla/iron_pickaxe.png) Iron or higher   |
| ![image](images/game/custom/other_mods/spinel.png) Spinel          | `3` to `6`          | `3` to `7`           | `4` to `8`            | `4` to `9`             | ![image](images/game/custom/vanilla/stone_pickaxe.png) Stone or higher |
| ![image](images/game/custom/other_mods/uranium.png) Uranium       | `4` to `8`          | `5` to `9`           | `5` to `10`           | `6` to `12`            | ![image](images/game/custom/vanilla/iron_pickaxe.png) Iron or higher   |

</div>

## Behavior
A limpet with a shell will resist all non-pickaxe attacks up to `12` hp. Limpets are capable of hiding in their shells, and they will do so when hit. Limpets that are hiding in their shell can be walked on, similar to a shulker.

When a player holds a pickaxe in their hand, a limpet will sit in place and quiver, while making whimpering noises. Striking them breaks their shell by a stage and initiates a chase, where the limpet will attempt to run away from the player. The pickaxe will enter a `4` second cooldown ( `80` ticks ) for every successful hit in survival mode.

Limpet shells have `3` breaking stages, after which the shell will completely break, leaving the limpet exposed and dropping its respective minerals. A partially broken shell can be repaired with its respective minerals. A limpet that has been repaired will not despawn. 

<div align="center">

| Limpet Type                                                      | Repair  Mineral                                                    | 
|------------------------------------------------------------------|--------------------------------------------------------------------| 
| ![image](images/game/custom/limpet_ores/none.png) None           | ![image](images/game/custom/vanilla/bone_meal.png) Bonemeal        |
| ![image](images/game/custom/limpet_ores/emerald.png) Emerald     | ![image](images/game/custom/vanilla/emerald.png) Emerald           |
| ![image](images/game/custom/limpet_ores/coal.png) Coal           | ![image](images/game/custom/vanilla/coal.png) Coal                 |
| ![image](images/game/custom/limpet_ores/lapis.png) Lapis Lazuli  | ![image](images/game/custom/vanilla/lapis_lazuli.png) Lapis Lazuli | 
| ![image](images/game/custom/limpet_ores/amethyst.png) Amethyst   |  ![image](images/game/custom/vanilla/amethyst_shard.png) Amethyst  | 
| ![image](images/game/custom/limpet_ores/diamond.png) Diamond     | ![image](images/game/custom/vanilla/diamond.png) Diamond           | 
| ![image](images/game/custom/limpet_ores/spinel.png) Spinel       | ![image](images/game/custom/other_mods/spinel.png) Spinel          | 
| ![image](images/game/custom/limpet_ores/uranium.png) Uranium     | ![image](images/game/custom/other_mods/uranium.png) Uranium        | 

</div>

Using a silk touch pickaxe on the limpet will remove only the minerals, leaving the shell intact. It will also grant the player an advancement.

## Advancements

<div align="center">

|                                       Icon                                       | Advancement                 | In-game description |
|:--------------------------------------------------------------------------------:|-----------------------------| ------- |
|         <img src="images/game/advancements/gold_digger.png" width="64"/>         | Gold Digger                 | Break the Shell of a Limpet to collect its Gem |
| <img src="images/game/advancements/the_conchequences_of_hiding.png" width="64"/> | The Conchequences of Hiding | Preserve a Limpet's Shell by breaking it with Silk Touch |

</div>

## Json Formatting
Limpet ores are completely data driven and customizable with datapacks, 
to add your own ore you have to make a `.json` file in the `gameplay/limpet_ores` folder of your datapack

they follow this template:

```json5
{
  "id": "species:nether_quartz",
  //Name, this is used for texture lookup.
  //For example this limpet's texture would be 
  //"assets/species/textures/entity/limpet/ores/nether_quartz.png"
  "item": "minecraft:quartz", 
  //The item it will drop.
  "block": "minecraft:nether_quartz_ore", 
  //The block it will refer to when playing sounds 
  //or looking for the appropriate tool.
  "maxCount": 6,
  //The maximum amount of item dropped, 
  //usually it drops around 3/4 of this
  "spawnWeight": 50,
  //Spawning weight
  "maxSpawnHeight": 64,
  //Maximum Y level at which it can spawn
  "minSpawnHeight": -32,
  //Minimum Y level at which it can spawn
  "location": "minecraft:nether_wastes"
  //This can be either a biome or a biome tag (indicated by the # sign)
  //remember that the location must also be in the #limpet_spawns tag and
  //mustn't be in the #without_limpet_spawns tag.
}
```



### Easter eggs
Limpets named `Gary` will take on a unique skin.

<div align="center">

<img src="images/game/renders/mob/limpet_gary.gif" width="512"/>

</div>