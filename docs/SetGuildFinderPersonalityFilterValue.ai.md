+++
title = "SetGuildFinderPersonalityFilterValue"
api_version = "101051"
category = "Guilds"
+++

# SetGuildFinderPersonalityFilterValue

Sets the filter value for a specific personality attribute in the guild finder.

## Signature

```lua
SetGuildFinderPersonalityFilterValue([GuildPersonalityAttributeValue|#GuildPersonalityAttributeValue] personality, bool hasPersonality)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| personality | [GuildPersonalityAttributeValue|#GuildPersonalityAttributeValue] | The personality attribute value to set. |
| hasPersonality | bool | True if the personality is selected, false otherwise. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local personalityItems = self.personalitiesDropdown:GetItems()
for _, item in ipairs(personalityItems) do
    SetGuildFinderPersonalityFilterValue(item.personalityValue, self.personalitiesDropdown:IsItemSelected(item))
end
