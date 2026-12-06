+++
title = "GetCombinationUnlockedCollectibleId"
api_version = "101051"
category = "Collectibles"
+++

# GetCombinationUnlockedCollectibleId

Returns the ID of the unlocked collectible at a specific index within a collectible combination.

## Signature

```lua
GetCombinationUnlockedCollectibleId(*integer* _combinationId_, *luaindex* _unlockedCollectibleIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| combinationId | integer | The ID of the collectible combination. |
| unlockedCollectibleIndex | luaindex | The index of the unlocked collectible within the combination. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| unlockedCollectibleId | integer | The ID of the unlocked collectible. |

## Example

```lua
local combinationId = 12345
local numUnlocks = GetCombinationNumUnlockedCollectibles(combinationId)
for i = 1, numUnlocks do
    local collectibleId = GetCombinationUnlockedCollectibleId(combinationId, i)
    print("Collectible ID: " .. collectibleId)
end
