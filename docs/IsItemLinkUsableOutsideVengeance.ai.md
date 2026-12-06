+++
title = "IsItemLinkUsableOutsideVengeance"
api_version = "101051"
category = "General"
+++

# IsItemLinkUsableOutsideVengeance

Checks if an item link is usable outside the Vengeance campaign.

## Signature

```lua
IsItemLinkUsableOutsideVengeance(*string* _itemLink_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canUseOutsideVengeance | bool | True if the item is usable outside Vengeance, false otherwise. |

## Example

```lua
if not IsItemLinkUsableOutsideVengeance(itemLink) then
    -- Handle item not usable outside Vengeance
end
