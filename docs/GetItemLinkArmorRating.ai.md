+++
title = "GetItemLinkArmorRating"
api_version = "101051"
category = "General"
+++

# GetItemLinkArmorRating

Returns the armor rating of an item link, optionally considering item condition.

## Signature

```lua
GetItemLinkArmorRating(string itemLink, bool considerCondition)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link string. |
| considerCondition | bool | If true, considers item condition; otherwise, ignores it. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| armorRating | integer | The armor rating value. |

## Example

```lua
local itemLink = "someItemLinkString"
local CONSIDER_CONDITION = true
local armorRating = GetItemLinkArmorRating(itemLink, not CONSIDER_CONDITION)
if armorRating > 0 then
    local effectiveArmorRating = GetItemLinkArmorRating(itemLink, CONSIDER_CONDITION)
end
