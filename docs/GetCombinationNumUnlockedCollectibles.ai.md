+++
title = "GetCombinationNumUnlockedCollectibles"
api_version = "101051"
category = "Collectibles"
+++

# GetCombinationNumUnlockedCollectibles

Returns the number of collectibles unlocked for a specific combination ID.

## Signature

```lua
GetCombinationNumUnlockedCollectibles(integer combinationId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| combinationId | integer | The ID of the collectible combination. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numUnlockedCollectibles | integer | The number of collectibles unlocked in the specified combination. |

## Example

```lua
local numCollectibleUnlocks = GetCombinationNumUnlockedCollectibles(combinationId)
for i = 1, numCollectibleUnlocks do
    local collectibleId = GetCombinationUnlockedCollectibleId(combinationId, i)
    -- Process collectibleId
end
