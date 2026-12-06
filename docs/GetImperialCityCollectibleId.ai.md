+++
title = "GetImperialCityCollectibleId"
api_version = "101051"
category = "Collectibles"
+++

# GetImperialCityCollectibleId

Returns the collectible ID required for the Imperial City campaign queue.

## Signature

```lua
GetImperialCityCollectibleId()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the Imperial City campaign collectible. |

## Example

```lua
local collectibleId = GetImperialCityCollectibleId()
local collectibleData = ZO_COLLECTIBLE_DATA_MANAGER:GetCollectibleDataById(collectibleId)
