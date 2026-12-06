+++
title = "WouldCollectibleBeHidden"
api_version = "101051"
category = "Collectibles"
+++

# WouldCollectibleBeHidden

Determines if a collectible is hidden for a specific actor category and identifies the highest priority visual layer that is currently showing.

## Signature

```lua
WouldCollectibleBeHidden(*integer* _collectibleId_, *[GameplayActorCategory|#GameplayActorCategory]* _actorCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible to check. |
| actorCategory | [GameplayActorCategory|#GameplayActorCategory] | The category of the actor to check against. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isHidden | bool | True if the collectible is hidden, false otherwise. |
| highestPriorityVisualLayerThatIsShowing | [VisualLayer|#VisualLayer] | The highest priority visual layer that is currently showing. |

## Example

```lua
local visualLayerHidden, highestPriorityVisualLayerThatIsShowing = WouldCollectibleBeHidden(collectibleId, actorCategory)
if visualLayerHidden then
    -- Handle the hidden state
end
