+++
title = "WouldOutfitBeHidden"
api_version = "101051"
category = "General"
+++

# WouldOutfitBeHidden

Determines if a specific outfit is hidden based on the provided actor category and returns the visual layer responsible for the hiding.

## Signature

```lua
WouldOutfitBeHidden(luaindex outfitIndex, GameplayActorCategory actorCategory)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| outfitIndex | luaindex | The index of the outfit to check. |
| actorCategory | GameplayActorCategory | The category of the actor (e.g., player, companion). |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isHidden | bool | True if the outfit is hidden, otherwise false. |
| highestPriorityVisualLayerThatIsShowing | VisualLayer | The visual layer that is causing the outfit to be hidden. |

## Example

```lua
local isHidden, highestPriorityVisualLayerThatIsShowing = WouldOutfitBeHidden(i, data.actorCategory)
