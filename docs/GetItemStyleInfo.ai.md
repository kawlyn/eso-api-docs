+++
title = "GetItemStyleInfo"
api_version = "101051"
category = "General"
+++

# GetItemStyleInfo

Returns a boolean indicating whether an item style should be hidden if locked.

## Signature

```lua
GetItemStyleInfo(*integer* _itemStyleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemStyleId | integer | The ID of the item style to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| alwaysHideIfLocked | bool | True if the style should be hidden when locked, otherwise false. |

## Example

```lua
local alwaysHideIfLocked = GetItemStyleInfo(validItemStyleId)
if meetsUsageRequirement and self:DoesStylePassFilter(validItemStyleId, alwaysHideIfLocked) then
    self.styleList:AddEntry({ craftingType = craftingInteractionType, itemStyleId = validItemStyleId, name = name, icon = icon })
end
