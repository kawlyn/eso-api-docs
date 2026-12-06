+++
title = "IsItemLinkOnlyUsableFromQuickslot"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# IsItemLinkOnlyUsableFromQuickslot

Checks if an item can only be used from the quickslot menu.

## Signature

```lua
IsItemLinkOnlyUsableFromQuickslot(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| onlyUsableFromQuickslot | bool | True if the item can only be used from the quickslot menu, false otherwise. |

## Example

```lua
local itemLink = GetItemLink(bagId, slotIndex)
if IsItemLinkOnlyUsableFromQuickslot(itemLink) then
    ZO_AlertEvent(EVENT_UI_ERROR, SI_ITEM_FORMAT_STR_ONLY_USABLE_FROM_ACTION_SLOT)
end
