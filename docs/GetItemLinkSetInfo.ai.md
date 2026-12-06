+++
title = "GetItemLinkSetInfo"
api_version = "101051"
category = "General"
+++

# GetItemLinkSetInfo

Retrieves information about item sets from an item link, including set name, equipped count, and set ID.

## Signature

```lua
GetItemLinkSetInfo(*string* _itemLink_, *bool* _equipped_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check. |
| equipped | bool | Whether the item is equipped. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasSet | bool | Whether the item belongs to a set. |
| setName | string | The name of the set. |
| numBonuses | integer | The number of set bonuses. |
| numNormalEquipped | integer | The number of normal pieces equipped. |
| maxEquipped | integer | The maximum number of pieces required for the set. |
| setId | integer | The ID of the set. |
| numPerfectedEquipped | integer | The number of perfected pieces equipped. |

## Example

```lua
local hasSet, setName, numBonuses, numNormalEquipped, maxEquipped, setId, numPerfectedEquipped = GetItemLinkSetInfo(itemLink)
if hasSet then
    local totalEquipped = zo_min(numNormalEquipped + numPerfectedEquipped, maxEquipped)
    local isPerfectedSet = GetItemSetUnperfectedSetId(setId) > 0
    local setSection = self:AcquireSection(self:GetStyle("bodySection"))
end
