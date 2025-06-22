<div align="center">

|     ![wraptor](images/game/renders/mob/wraptor.gif)     | 
|:-------------------------------------------------------:|
| ![spawn_egg](images/game/custom/spawn_eggs/wraptor.png) |

| Attribute    | Value                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| --------: |:-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Health points** | `18` ( ![image](images/game/custom/heart_full.png) x `9` )                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| **Behavior** | Neutral                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| **Attack Strength** | Easy: 3 (![image](images/game/custom/heart_full.png)![image](images/game/custom/heart_half.png)) <br /> Normal: 5 (![image](images/game/custom/heart_full.png)![image](images/game/custom/heart_full.png)![image](images/game/custom/heart_half.png)) <br /> Hard: 7 (![image](images/game/custom/heart_full.png)![image](images/game/custom/heart_full.png)![image](images/game/custom/heart_full.png)![image](images/game/custom/heart_half.png)) <br /> |
| **Mob ID** | `species:wraptor`                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |

</div>

* Wraptors will be remodelled in version 3.0, the wiki here is displaying the new designs

A large, neutral avian found in warped forests, these creatures can be spotted donning glamorous turquoise coats, and with the right care, can prove to be a reliable source of feathers. Beware their tempers, however, as wild Wraptors will burst into a flurry of rage if completely bereaved of their plumage. Designed by [Noonyeyz](https://github.com/Peculiar-Room/Species/wiki#development). 

## Spawning
Wraptors are found in flocks of `4` to `6` in warped forests, respawning over time. They can spawn at any light level and on most solid blocks other than warped nether wart blocks.

Wraptors ( and their [eggs](https://github.com/Peculiar-Room/Species/wiki/Wraptor#wraptor-egg) ) can also be found in the [wraptor coop](https://github.com/Peculiar-Room/Species/wiki/Wraptor-Coop) structure.

## Drops

### On Death
| Item | Roll Chance | Quantity  (Default) | Quantity (Looting I) | Quantity (Looting II) | Quantity (Looting III) |
| :--------: | :------- | :------- | :------- | :------- | :------- |
| ![image](https://github.com/user-attachments/assets/8c8aa768-74bb-4ffe-8f09-c57b1c22906a) Feather | `100%` | `1`-`2` | `1`-`2` | `1`-`2` | `1`-`2` |

- `1`-`3` experience points when killed by a player or tamed wolf. Baby wraptors (?)

### Shearing
Each time they are sheared, wraptors give `2`-`7` feathers and do not take any damage. 
This is not affected by Fortune or Looting.
* from version 3.0 onwards wraptor will give `1`-`4` feathers

### Breeding
Upon successful breeding, `1`–`7` experience points is dropped.

## Behavior

Wraptors attack wither skeletons. Subsequently, wither skeletons are afraid of wraptors. Wraptors are also immune to the wither effect, and will take no damage from it.

When in the overworld or the end, wraptors begin to shiver. A few seconds after shivering, they will gradually lose their feathers, one stage at a time. They will not grow back unless the wraptor is returned to the nether. 

### Despawning
Naturally spawned wraptors will despawn over time, you can prevent this by simply interacting them successfully once, like feeding them in order to breed them or shearing them.

### Shearing 
Wraptors have `4` stages of feathers. Each stage can be sheared once to drop feathers. After being completely sheared, a pair of hidden wings will be revealed, and the wraptor will roar and attack the player that sheared it. Wraptors that have been hatched from eggs will not attack players when sheared fully. 

* from version 3.0 onwards wraptor will have `5` stages of feathers

`150` seconds (`450` ticks) after being sheared, wraptors will begin to regrow their feathers, one stage at a time. 

### Breeding

A wraptor will lay a single egg after breeding. Feeding two wraptors any item from the `#wraptor_breed_items` tag will result in them entering love mode. By default, the tag contains only shroomlights. 

**Egg laying**
Bred wraptors will lay a single egg on any block in the `#wraptor_nesting_blocks` tag. By default, the tag contains magma blocks, warped wart blocks, warped nylium, soul soil and soul sand. 

**Egg hatching and baby wraptors**

A [wraptor egg](https://github.com/Peculiar-Room/Species/wiki/Wraptor#wraptor-egg) must be hatched by dropping two anvils on them from `6` blocks or higher.

Baby wraptors born from eggs will not despawn naturally. Baby wraptors have natural regeneration. When a hatched wraptor grows up, it will not attack players when sheared fully, and can be leashed.

## Easter eggs 
Wraptors named `suzie` or `goth` will take on a unique skin. 
* from version 3.0 onwards the naming requirements will be either `susie` or `goth`

![wraptor](images/game/renders/mob/wraptor_susie.gif)

## Related Features
### Wraptor Egg
<div align="center">

| ![wraptor egg](https://github.com/user-attachments/assets/0af89dc2-1975-439d-8f03-5f8fc79709fb) |
| :--------: |
| ![image](https://github.com/user-attachments/assets/6c87debd-6346-4767-b8b2-bcd7d098b757) |

| Attribute    | Value |
| :-------- | :------- |
| Stackable | Yes (64) |
| Tool | ![image](https://github.com/user-attachments/assets/869d43f2-e8d1-4050-a657-0c664a4cd8ba) |
| Block ID | `species:wraptor_egg` |

</div>

A wraptor egg will not hatch naturally. Instead, they must have an anvil dropped on them from a minimum of `6` blocks up. Every anvil drop progresses the egg's hatching by `1` cracking stage. This must be done `2` times in order for the egg to hatch. Eggs can be broken faster using a hoe. Breaking a partially cracked egg will yield a [cracked wraptor egg](https://github.com/Peculiar-Room/Species/wiki/Wraptor#cracked-wraptor-egg).

### Cracked Wraptor Egg
<div align="center">

| ![image](https://github.com/user-attachments/assets/73a6d842-2d8f-4bca-b1da-5bafa629993a) |
| :--------: |

| Attribute    | Value |
| :-------- | :------- |
| Stackable | Yes (64) |
| Restores | 7 (![image](https://github.com/user-attachments/assets/a83c0194-f255-4296-a097-4d6c76c78d71)![image](https://github.com/user-attachments/assets/d68e39b2-bbe2-406c-b929-0f5928872f94)![image](https://github.com/user-attachments/assets/d68e39b2-bbe2-406c-b929-0f5928872f94)![image](https://github.com/user-attachments/assets/d68e39b2-bbe2-406c-b929-0f5928872f94)) |
| Status effects | ![image](https://github.com/user-attachments/assets/f0de282c-1d37-45d6-806b-af7032c2bc4b) Wither Resistance (1:30) |
| Item ID | `species:cracked_wraptor_egg` |

</div>

When eaten, a cracked wraptor egg restores `5` hunger points and `3.2` saturation points. It also applies a Wither Resistance effect lasting `90` seconds on the player. This will prevent the wither effect being inflicted on the player, and will remove the wither effect if it is already applied. 

## Advancements
| Icon   | Advancement | In-game description |
| :--------: | ------- | ------- |
| ![image](https://github.com/user-attachments/assets/1f1d8c51-bdc9-40f0-b86a-e2a5fe0bcab7) | Clever Girl | Shear a Wraptor completely and face the consequences |
| ![image](https://github.com/user-attachments/assets/a4693fd0-04a7-42f7-9c61-006d24fda546) | Tough Love | Hatch a Wraptor Egg using an Anvil |