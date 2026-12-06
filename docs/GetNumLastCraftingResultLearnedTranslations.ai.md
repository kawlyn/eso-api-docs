+++
title = "GetNumLastCraftingResultLearnedTranslations"
api_version = "101051"
category = "General"
+++

# GetNumLastCraftingResultLearnedTranslations

Returns the number of learned translations from the last crafting result.

## Signature

```lua
GetNumLastCraftingResultLearnedTranslations()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numLearnedTranslations | integer | The number of learned translations from the last crafting result. |

## Example

```lua
local numTranslation = GetNumLastCraftingResultLearnedTranslations()
for i = 1, numTranslation do
    local translationName, itemName, icon, _, _, _, _, displayQuality = GetLastCraftingResultLearnedTranslationInfo(i)
end
