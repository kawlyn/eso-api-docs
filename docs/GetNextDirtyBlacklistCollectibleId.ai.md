+++
title = "GetNextDirtyBlacklistCollectibleId"
api_version = "101051"
category = "Collectibles"
+++

# GetNextDirtyBlacklistCollectibleId

Returns the next collectible ID in the dirty blacklist state after the specified ID.

## Signature

```lua
GetNextDirtyBlacklistCollectibleId(*integer:nilable* _lastCollectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| lastCollectibleId | integer:nilable | The last collectible ID to check from. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| nextCollectibleId | integer:nilable | The next collectible ID in the dirty blacklist state. |

## Example

```lua
local lastCollectibleId = nil
local nextCollectibleId = GetNextDirtyBlacklistCollectibleId(lastCollectibleId)
while nextCollectibleId do
    -- Process the collectible
    lastCollectibleId = nextCollectibleId
    nextCollectibleId = GetNextDirtyBlacklistCollectibleId(nextCollectibleId)
end
