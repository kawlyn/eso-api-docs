+++
title = "GetItemLinkSiegeType"
api_version = "101051"
category = "General"
+++

# GetItemLinkSiegeType

Returns the specific type of siege weapon represented by the provided item link.

## Signature

```lua
GetItemLinkSiegeType(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| siegeType | SiegeType | The type of siege weapon represented by the item link. |

## Example

```lua
local siegeType = GetItemLinkSiegeType(itemLink)
if siegeType ~= SIEGE_TYPE_NONE then
    topSection:AddLine(GetString("SI_SIEGETYPE", siegeType))
end
