<div align="center">

|                 <img src="images/game/renders/mob/birt.png" width="512"/>                  | 
|:-------------------------------------------------------------------------------------:|
| [<img src="images/game/custom/spawn_eggs/birt.png" width="64"/>](## 'Birt Spawn Egg') |

| Attribute    | Value |
| --------: | :------- |
| **Health points** | `10` &nbsp;( <img src="images/game/custom/heart_full.png" width="16"/><img src="images/game/custom/heart_full.png" width="16"/><img src="images/game/custom/heart_full.png" width="16"/><img src="images/game/custom/heart_full.png" width="16"/><img src="images/game/custom/heart_full.png" width="16"/> ) |
| **Behavior** | Neutral |
| **Mob ID** | `species:birt` |


</div>

Birts are not-quite-birds that flock in birch forests. They often gather and plot in their nests, and are able to communicate with each other over long distances using a long antenna on the top of their heads. Their eggs are extremely tough and can concuss mobs or players if thrown at them. Designed by [Floofhips](https://github.com/Peculiar-Room/Species/wiki#development). 

## Spawning
Naturally generated [birt dwellings](https://github.com/Peculiar-Room/Species/wiki/birt-dwelling) generate with `2` to `3` birts in them. Birt dwellings can generate on [birted birches](https://github.com/Peculiar-Room/Species/wiki/birted-birch)

</div>

## Drops

- `1`-`3` experience points when killed by a player or tamed animal. Like other baby animals, killing a baby birt yields no experience.

## Behavior
Birts hover a few blocks off the ground, and they often land on the ground. Despite having babies, birts cannot be bred - the only way to spawn a baby birt is by throwing a [birt egg](https://github.com/Peculiar-Room/Species/wiki/birt-egg).

Birts have a unique way of communicating - when two birts are near each other, their antennae and eyes may vibrate and flash, alongside their entire bodies. After a few seconds of flashing, the birt will send a signal to the other birt in the interaction. This behavior has no affect on the player. 

### Housing

Birts can enter and leave birt dwellings. Up to `3` birts can fit in a dwelling. Birts return to their nests at day, and only leave at night. Birts will attempt to come back to their dwellings when they are more than `22` blocks away, however they are able to venture further in order to pursue a target.

Every morning, a birt egg is spawned per birt in a nest. These eggs can be harvested by right clicking the dwelling. 

### Attacking
Birts will attack any players that destroy birt dwellings that they are inside or nearby. They will also attack any players that harvest eggs from their birt dwellings.

### Loud Sounds
Certain loud sounds can intefere with a birts antenna. This interference turns aggravated birts passive. Loud sounds played within `16` blocks of a birt will pacify them. Loud sounds played within `8` blocks of a dwelling also allow the player to collect eggs from a dwelling without aggravating them. 

Sounds that are considered as loud sounds are explosions, playing goat horns, playing a music disc on a jukebox, or ringing a bell.

## Related Features

### Birted Birch
Birted birches are unique birch trees that can spawn in any biome tagged `#birt_tree_spawns_in`. By default, this includes the forest, flower forest, birch forest and old growth birch forest. Birted birches can have `2` to `3` birt dwellings on them.

<div align="center">

![birted_birch](images/game/renders/generation/birted_birch.png)

</div>

### Birt Dwelling

<div align="center">

|                        ![birt_dwelling](images/game/renders/block/birt_dwelling.gif)                        |
|:-----------------------------------------------------------------------------------------------------------:|
| ![birt_dwelling_inventory](https://github.com/user-attachments/assets/b8b0106f-8e5b-4cf2-b64f-c2fbbaf06263) |

| Attribute    | Value                                                       |
| :-------- |:------------------------------------------------------------|
| Stackable | Yes (64) without birts inside <br /> No with birt(s) inside |
| Tool | ![axe](images/game/custom/tool_axe.png)                     |
| Block ID | `species:birt_dwelling`                                     |

</div>

Birt dwellings can spawn on birted birches. Naturally generated birt dwellings can have `2` to `3` birts inside them.

Birt dwellings can also be crafted with birt eggs and a birch log. 
| Ingredients    | Crafting recipe |
| :-------- | :-------: |
| Birt Eggs <br /> + Birch Log | ![crafting](images/game/recipe/birt_dwelling.png) |

Up to `3` birts can fit in a dwelling. If a birt dwelling is broken with a tool not enchanted with silk touch, it drops itself and any birts inside emerge angry at the player. Nearby birts will also become angry and attack. If a silk touch tool is used, the birt dwelling drops itself and any birts inside remain inside, and any birts nearby do not become angry.

A single birt egg will be spawned every-day within a birt dwelling, per birt  inside. Up to `5` eggs can be stored within one dwelling. These eggs can be harvested by right-clicking the birt dwelling. Doing so aggravates the birts inside. In order to harvest eggs without aggravating the birts inside, the player must make [loud sounds](https://github.com/Peculiar-Room/Species/wiki/Birt#loud-sounds) within `8` blocks of the dwelling. 

### Birt Egg
<div align="center">

|                      ![birt_egg](images/game/upscaled_textures/item/birt_egg.png)                      | 
|:------------------------------------------------------------------------------------------------------:|
| ![birt_egg_inventory](https://github.com/user-attachments/assets/9a463e81-0e27-4fe8-9897-2253174f8d28) |

| Attribute    | Value |
| :-------- | :------- |
| Stackable | Yes (16) |
| Item ID | `species:birt_egg` |

</div>

**Spawning Birts**

When thrown by a dispenser or by pressing the use button, a birt egg has a `1⁄8` (`12.5%`) chance of spawning a baby birt. If this occurs, there is a `1⁄32` (`3.125%`) chance of spawning three additional baby birts (on average, `1` out of every `256` eggs spawns `4` birts). In other words, whenever an egg is thrown, there is a `31⁄256` chance of spawning `1` birt and a `1⁄256` chance of spawning `4` birts.

**Combat**

Players or dispensers are able to throw birt eggs as projectiles and deal damage to other mobs or players. They deal `2` hp on impact, and also apply a new effect 'Birted' for `3` seconds ( `60` ticks ).

**Birted**

Birted is an effect that prevents mobs or players from jumping or walking. It also prevents them from receiving knockback. A circle of moving birt particles will spawn around the afflicted mob or player. 

A mob or player hit by a birt egg without the birted effect already applied will play a custom 'stunning' sound. 

### dial
<div align="center">

|                  ![dial](images/game/upscaled_textures/item/music_disc_dial.png)                   | 
|:--------------------------------------------------------------------------------------------------:|
| ![dial_inventory](https://github.com/user-attachments/assets/ffd78f2c-0ae1-408e-9ca3-1624334a1a56) |

| Attribute    | Value |
| :-------- | :------- |
| Stackable | No |
| Item ID | `species:music_disc_dial` |

</div>

The disc 'dial' can be crafted using disc 5 fragments and a birt egg. 
| Ingredients    | Crafting recipe |
| :-------- | :-------: |
| Birt Egg <br /> + Disc Fragments | ![image](https://github.com/user-attachments/assets/10e77390-79e5-4e59-9493-baef1d6b5169) |

## Advancements
| Icon   | Advancement | In-game description |
| :--------: | ------- | ------- |
| ![image](https://github.com/user-attachments/assets/83a58361-ce93-4d6a-a222-d9d3dd622cf1) | Birt is the word | Throw a birt egg at a warden and live to tell the tale |