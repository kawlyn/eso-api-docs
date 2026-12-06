+++
title = "SetGuildFinderActivityFilterValue"
api_version = "101051"
category = "Guilds"
+++

# SetGuildFinderActivityFilterValue

Sets the filter value for a specific activity attribute in the guild finder.

## Signature

```lua
SetGuildFinderActivityFilterValue(activity, hasActivity)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activity | GuildActivityAttributeValue|#GuildActivityAttributeValue | The specific activity attribute value to set. |
| hasActivity | bool | A boolean indicating whether the activity is currently selected. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local activityItems = self:GetItems()
for _, item in ipairs(activityItems) do
    SetGuildFinderActivityFilterValue(item.activityValue, self:IsItemSelected(item))
end
