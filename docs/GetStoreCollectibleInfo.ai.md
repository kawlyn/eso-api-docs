+++
title = "GetStoreCollectibleInfo"
api_version = "101051"
category = "Collectibles"
+++

# GetStoreCollectibleInfo

Returns the collectible ID and ownership status for a given store entry index.

## Signature

```lua
GetStoreCollectibleInfo(*luaindex* _entryIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| entryIndex | luaindex | The index of the store entry. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible. |
| owned | bool | Whether the collectible is owned. |

## Example

```lua
local collectibleId = GetStoreCollectibleInfo(storeEntryIndex)
local collectibleData = ZO_COLLECTIBLE_DATA_MANAGER:GetCollectibleDataById(collectibleId)
