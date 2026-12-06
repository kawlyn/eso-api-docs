+++
title = "GetNextDirtyUnlockStateCollectibleId"
api_version = "101051"
category = "Collectibles"
+++

# GetNextDirtyUnlockStateCollectibleId

Returns the ID of the next collectible with a dirty unlock state, starting from a specified ID.

## Signature

```lua
GetNextDirtyUnlockStateCollectibleId(*integer:nilable* _lastCollectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| lastCollectibleId | integer:nilable | The ID of the last collectible checked. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| nextCollectibleId | integer:nilable | The ID of the next collectible with a dirty unlock state, or nil if none remain. |

## Example

```lua
local function GetNextDirtyUnlockStateCollectibleIdIter(_, lastCollectibleId)
    return GetNextDirtyUnlockStateCollectibleId(lastCollectibleId)
end

for collectibleId in GetNextDirtyUnlockStateCollectibleIdIter do
    -- Process collectibleId
end
