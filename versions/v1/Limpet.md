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

| Limpet Type                                                     | Y-Level                                                                                                   | Biome                                                                                                                                                                                                           |                             Spawn Weight                             | Mod Exclusive                                                                              |
|:----------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|:--------------------------------------------------------------------:|--------------------------------------------------------------------------------------------|
| ![image](images/game/custom/limpet_ores/emerald.png) Emerald    | Above `64` <br /> `30` to `64` <br />  `16` to `30` <br /> `16` to `30`                                   | [`#minecraft:is_mountain`](https://minecraft.wiki/w/Tag)<br/>[`#minecraft:is_mountain`](https://minecraft.wiki/w/Tag)<br/>[`#minecraft:is_mountain`](https://minecraft.wiki/w/Tag)<br /> ANY                    |               `80`<br />`30`<br />`20`<br />`5`<br />                | No                                                                                         |
| ![image](images/game/custom/limpet_ores/coal.png) Coal          | Above `64` <br /> `30` to `64` <br />  `16` to `30` <br /> Above `30`<br /> `16` to `30`<br /> Below `16` | [`#minecraft:is_mountain`](https://minecraft.wiki/w/Tag)<br/>[`#minecraft:is_mountain`](https://minecraft.wiki/w/Tag)<br/>[`#minecraft:is_mountain`](https://minecraft.wiki/w/Tag)<br /> ANY<br /> ANY<br /> ANY | `20` <br /> `50` <br /> `60` <br />`80` <br />`65` <br />`45` <br /> | No                                                                                         |
| ![image](images/game/custom/limpet_ores/lapis.png) Lapis Lazuli | `30` to `64` <br />  `16` to `30` <br />Above `30` <br /> `16` to `30`<br /> Below `16`                   | [`#minecraft:is_mountain`](https://minecraft.wiki/w/Tag)<br/>[`#minecraft:is_mountain`](https://minecraft.wiki/w/Tag)<br/>ANY<br />ANY<br />ANY<br />                                                           |         `20` <br /> `10` <br /> `20` <br /> `20` <br /> `20`         | No                                                                                         |
| ![image](images/game/custom/limpet_ores/amethyst.png) Amethyst  | `16` to `30`                                                                                              | ANY                                                                                                                                                                                                             |                                 `10`                                 | No                                                                                         |
| ![image](images/game/custom/limpet_ores/diamond.png) Diamond    | Below `16`                                                                                                | ANY                                                                                                                                                                                                             |                                 `35`                                 | No                                                                                         |
| ![image](images/game/custom/limpet_ores/spinel.png) Spinel      | `-32` to `64`                                                                                             | ANY                                                                                                                                                                                                             |                                 `50`                                 | Yes, ([Caverns & Chasms](https://www.curseforge.com/minecraft/mc-mods/caverns-and-chasms)) |
| ![image](images/game/custom/limpet_ores/uranium.png) Uranium    | ANY                                                                                                       | `alexscaves:toxic_caves`                                                                                                                                                                                        |                                 `10`                                 | Yes,  ([Alex's Caves](https://www.curseforge.com/minecraft/mc-mods/alexs-caves))           |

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

| Item                                                                                                   | Quantity  (Default) | Quantity (Fortune I) | Quantity (Fortune II) | Quantity (Fortune III) | Tool                                                                                                      
|:-------------------------------------------------------------------------------------------------------|:--------------------|:---------------------|:----------------------|:-----------------------|:----------------------------------------------------------------------------------------------------------|
| ![image](https://github.com/user-attachments/assets/8d215805-f0fc-4541-a9f1-32af3967cace) Emerald      | `4` to `8`          | `5` to `9`           | `5` to `10`           | `6` to `12`            | ![image](https://github.com/user-attachments/assets/a96b1c30-212d-4ca4-bdbf-d0935839f330) Iron or higher  |
| ![image](https://github.com/user-attachments/assets/379c0493-ea4f-4a08-864a-3004cffd9cb1) Coal         | `12` to `24`        | `14` to `28`         | `16` to `31`          | `17` to `35`           | ![image](https://github.com/user-attachments/assets/e1516b2f-9c2d-4996-b32b-f55656890e54) Wood or higher  |
| ![image](https://github.com/user-attachments/assets/bf2f5cec-8ec8-402c-a280-e3b8a8ece054) Lapis Lazuli | `8` to `16`         | `9` to `18`          | `10` to `21`          | `12` to `23`           | ![image](https://github.com/user-attachments/assets/e1516b2f-9c2d-4996-b32b-f55656890e54) Wood or higher  |
| ![image](https://github.com/user-attachments/assets/e3d3e2e7-e8dc-4cec-b7fc-5082e2565274) Amethyst     | `4` to `8`          | `5` to `9`           | `5` to `10`           | `6` to `12`            | ![image](https://github.com/user-attachments/assets/e1516b2f-9c2d-4996-b32b-f55656890e54) Wood or higher  |
| ![image](https://github.com/user-attachments/assets/4056313d-d252-40c1-b14e-7f1ed4ff931c) Diamond      | `3` to `6`          | `3` to `7`           | `4` to `8`            | `4` to `9`             | ![image](https://github.com/user-attachments/assets/a96b1c30-212d-4ca4-bdbf-d0935839f330) Iron or higher  |
| ![image]() Spinel                                                                                      | `3` to `6`          | `3` to `7`           | `4` to `8`            | `4` to `9`             | ![image]() Stone or higher                                                                                |
| ![image]() Uranium                                                                                     | `4` to `8`          | `5` to `9`           | `5` to `10`           | `6` to `12`            | ![image](https://github.com/user-attachments/assets/a96b1c30-212d-4ca4-bdbf-d0935839f330) Iron or higher  |

## Behavior
A limpet with a shell will resist all non-pickaxe attacks up to `12` hp. Limpets are capable of hiding in their shells, and they will do so when hit. Limpets that are hiding in their shell can be walked on, similar to a shulker.

When a player holds a pickaxe in their hand, a limpet will sit in place and quiver, while making whimpering noises. Striking them breaks their shell by a stage and initiates a chase, where the limpet will attempt to run away from the player. The pickaxe will enter a `4` second cooldown ( `80` ticks ) for every successful hit in survival mode.

Limpet shells have `3` breaking stages, after which the shell will completely break, leaving the limpet exposed and dropping its respective minerals. A partially broken shell can be repaired with its respective minerals. A limpet that has been repaired will not despawn. 

| Limpet Type   | Repair  Mineral | 
| -------- | ------- | 
| ![image](https://github.com/user-attachments/assets/f05e03c0-37bc-4172-b54e-0f482a17869e) None | ![image](https://github.com/user-attachments/assets/32465601-d0d3-490e-b417-61afa7f3e6bc) Bonemeal |
| ![image](https://i.imgur.com/cOWBtY2.png) Emerald | ![image](https://github.com/user-attachments/assets/8d215805-f0fc-4541-a9f1-32af3967cace) Emerald |
| ![image](https://i.imgur.com/wleXY2u.png) Coal | ![image](https://github.com/user-attachments/assets/379c0493-ea4f-4a08-864a-3004cffd9cb1) Coal |
| ![image](https://i.imgur.com/f1xvvZl.png) Lapis Lazuli | ![image](https://github.com/user-attachments/assets/bf2f5cec-8ec8-402c-a280-e3b8a8ece054) Lapis Lazuli | 
| ![image](https://github.com/user-attachments/assets/b4bb70cc-c749-4bb6-a017-4cc819f9f521) Amethyst |![image](https://github.com/user-attachments/assets/e3d3e2e7-e8dc-4cec-b7fc-5082e2565274) Amethyst| 
| ![image](https://github.com/user-attachments/assets/4fc1c291-c580-44be-9776-4ee9ba6a6585) Diamond |  ![image](https://github.com/user-attachments/assets/4056313d-d252-40c1-b14e-7f1ed4ff931c) Diamond | 

Using a silk touch pickaxe on the limpet will remove only the minerals, leaving the shell intact. It will also grant the player an advancement.

## Advancements
| Icon   | Advancement | In-game description |
| :--------: | ------- | ------- |
| ![image](https://github.com/user-attachments/assets/cfaa487b-e847-475c-973a-782963319187) | The Conchequences of Hiding | Break the Shell of a Limpet using Silk Touch |


### Easter eggs
Limpets named `Gary` will take on a unique skin.
<img src="images/game/renders/mob/limpet_gary.gif" width="512"/>
