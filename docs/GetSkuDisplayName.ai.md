+++
title = "GetSkuDisplayName"
api_version = "101051"
category = "General"
+++

# GetSkuDisplayName

Returns the display name for a given SKU definition ID.

## Signature

```lua
GetSkuDisplayName(*integer* _skuDefId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skuDefId | integer | The unique identifier for the SKU definition. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| displayName | string | The display name of the SKU. |

## Example

```lua
local displayName = GetSkuDisplayName(skuId)
