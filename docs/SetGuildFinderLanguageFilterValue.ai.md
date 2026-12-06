+++
title = "SetGuildFinderLanguageFilterValue"
api_version = "101051"
category = "Guilds"
+++

# SetGuildFinderLanguageFilterValue

Sets the language filter value for the guild finder based on a specific language attribute and selection status.

## Signature

```lua
SetGuildFinderLanguageFilterValue([GuildLanguageAttributeValue|#GuildLanguageAttributeValue] language, bool hasLanguage)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| language | [GuildLanguageAttributeValue|#GuildLanguageAttributeValue] | The language attribute to set. |
| hasLanguage | bool | Indicates whether the language is currently selected. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local languageItems = dialog.languagesComboBox:GetItems()
for _, item in ipairs(languageItems) do
    SetGuildFinderLanguageFilterValue(item.value, dialog.languagesComboBox:IsItemSelected(item))
end
