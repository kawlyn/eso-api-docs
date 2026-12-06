+++
title = "SetGuildFinderSizeFilterValue"
api_version = "101051"
category = "Guilds"
+++

# SetGuildFinderSizeFilterValue

Sets the filter value for the guild size attribute in the guild finder.

## Signature

```lua
SetGuildFinderSizeFilterValue([GuildSizeAttributeValue|#GuildSizeAttributeValue] size, bool hasSize)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| size | [GuildSizeAttributeValue|#GuildSizeAttributeValue] | The specific guild size attribute to set. |
| hasSize | bool | A boolean indicating whether the size is currently selected. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local sizeItems = dialog.sizeComboBox:GetItems()
for _, item in ipairs(sizeItems) do
    SetGuildFinderSizeFilterValue(item.value, dialog.sizeComboBox:IsItemSelected(item))
end
