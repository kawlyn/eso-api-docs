+++
title = "GetStoreEntryMaxBuyable"
api_version = "101051"
category = "General"
+++

# GetStoreEntryMaxBuyable

Returns the maximum number of items that can be purchased for the specified store entry.

## Signature

```lua
GetStoreEntryMaxBuyable(luaindex entryIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| entryIndex | luaindex | The index of the store entry. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| quantity | integer | The maximum number of items that can be purchased for the entry. |

## Example

```lua
local maxQuantity = GetStoreEntryMaxBuyable(1)
