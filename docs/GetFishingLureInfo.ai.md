+++
title = "GetFishingLureInfo"
api_version = "101051"
category = "General"
+++

# GetFishingLureInfo

Returns information about a specific fishing lure, including its name, icon, stack count, sell price, and quality.

## Signature

```lua
GetFishingLureInfo(lureIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| lureIndex | luaindex | The index of the fishing lure to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the fishing lure. |
| icon | textureName | The icon of the fishing lure. |
| stack | integer | The stack count of the fishing lure. |
| sellPrice | integer | The sell price of the fishing lure. |
| quality | [ItemQuality|#ItemQuality] | The quality of the fishing lure. |

## Example

```lua
local name, icon, stack, sellPrice, quality = GetFishingLureInfo(lureIndex)
