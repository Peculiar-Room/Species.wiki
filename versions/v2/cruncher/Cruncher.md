<div align="center">

|   <img src="images/game/renders/mob/cruncher.png" width="512"/>    | 
|:------------------------------------------------------------------:|
| <img src="images/game/custom/spawn_eggs/cruncher.png" width="64"/> |

|         Attribute | Value                                                                                                                                                                            |
|------------------:|:---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|       **Version** | [<img src="images/game/upscaled_textures/item/advancements/v2.png" alt="Update Two" width="64" />](https://github.com/Peculiar-Room/Species/wiki/%28v2%29-Mobs-That-Time-Forgot) |
| **Health points** | `500` ( ![image](images/game/custom/heart_full.png) x `250` )                                                                                                                    |
|      **Behavior** | Aggressive                                                                                                                                                                       |
|        **Mob ID** | `species:cruncher`                                                                                                                                                               |

</div>

Behold, the former ruler of the Overworld. The Cruncher is a titan of times gone by, a beast that once had a tyrannical grip on all mobs living
Designed by [Noonyeyz](https://github.com/Peculiar-Room/Species/wiki#development).

0.75 knockback resistance
doesn't spawn in peaceful
cruncher spawns as a boss mob, but can be pacified into a regular mob
when spawned and the boss even starts, you will need to deal damage in order to stun it and then feed it 3 times in order to pacify it. The cruncher gets stunned everytime its health goes lower than the 0.75% of its max health, so everytime you deal 125 damage. when stunned it can be fed anything from the #species:cruncher_eats tag to make its hunger go down and continue the fight. When stunned it heals 1 hp per tick. Everytime it gets stunned, it gets stunned for 15 seconds, if you don't feed it in that time span it will go back to normal
crunchers in boss mode can destroy leaves
crunchers can only be leashed when not in boss mode
crunchers have 2 attacks, a roar and a stomp attack. The stomp attack deals aoe 8 damage around it that scales depending on how far from it you are, The roar attack inflicts weakness and slowness to everything around it
crunchers only target players and mobs that hit it
pacified crunchers work as mobile mob farms, they gain a ui that you can use to tell them which mob to hunt. Everyday in the morning they will spit a cruncher pellet that contains a large quantity of mob drops of the mob they're hunting. They can spit up to 10 pellets at a time.
## Spawning


## Drops

## Behavior
Crunchers are naturally hostile however, they can be pacified.
### Combat
Cruncher's will spawn in boss mode with a boss bar that reads "Cruncher's Appetite". They will initiate every battle with a roar. Their roar grants weakness I and slowness I for [time amount]. They will continue to roar periodically when in combat. When within range, Crunchers will attempt to attack the player. Their attack is deadly and deals [damage amount] if the player is within range however, the damage falls off the further you are from the central point of damage.
### Pacifying
When a hostile Cruncher has 25% of its health the Cruncher will become stunned and lower its head and have several meat haunch particles circling above. It will remain in this state for [time duration] or until fed [Cruncher Food items]. Once feeding the Cruncher, the "Cruncher's Appetite" meter at the top of the screen will lower, indicating progress. Once completely depleted, the Cruncher will become pacified.

### Hunting

## Json Formatting
Hunted mobs is data driven and its jsons can be found in data/ "mod or datapack id" /gameplay/cruncher_pellets and look like this
[json format]
max and min tries decides how many drops you will get, item is the item you put in the gui, type is the mob that corresponds to the item. More than one item can correspond to one mob
## Advancements

<div align="center">

|                                  Icon                                   | Advancement        | In-game description                      |
|:-----------------------------------------------------------------------:|--------------------|------------------------------------------|
| <img src="images/game/advancements/tastes_interesting.png" width="64"/> | Tastes Interesting | Obtain a Cruncher Egg                    |
|   <img src="images/game/advancements/feed_the_beast.png" width="64"/>   | Feed the Beast     | Satiate the Cruncher's appetite          |
|     <img src="images/game/advancements/we're_back.png" width="64"/>     | We're Back         | Have all Ancient Eggs in your inventory  |

</div>
<div align="center">

## Related Features

|                                                                               Cruncher Egg                                                                               |   Cruncher Pellet |                                                                       Gut Feeling (Effect)                                                                       |
|:------------------------------------------------------------------------------------------------------------------------------------------------------------------------:|:--------------------------------------------------------------------------------------------------------------------------------------------------------------:|:----------------------------------------------------------------------------------------------------------------------------------------------------------------:|
|      [<img src="images/game/upscaled_textures/item/cruncher_egg.png" alt="Cruncher Egg" width="64" />](https://github.com/Peculiar-Room/Species/wiki/Cruncher-Egg)       | [<img src="images/game/renders/block/cruncher_pellet.png" alt="Cruncher Pellet" width="100" />](https://github.com/Peculiar-Room/Species/wiki/Cruncher-Pellet) | [<img src="images/game/upscaled_textures/mob_effect/gut_feeling.png" alt="Gut Feeling" width="64" />](https://github.com/Peculiar-Room/Species/wiki/Gut-Feeling) |

</div>