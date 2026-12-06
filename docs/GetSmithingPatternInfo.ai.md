+++
title = "GetSmithingPatternInfo"
api_version = "101051"
category = "General"
+++

# GetSmithingPatternInfo

Retrieves information about a smithing pattern, including its name, icon, and trait requirements.

## Signature

```lua
GetSmithingPatternInfo(luaindex patternIndex, luaindex:nilable materialIndexOverride, integer:nilable materialQuanityOverride, integer:nilable styleOverride, [ItemTraitType|#ItemTraitType]:nilable traitTypeOverride)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| patternIndex | luaindex | The index of the smithing pattern. |
| materialIndexOverride | luaindex:nilable | The index of the material to override. |
| materialQuanityOverride | integer:nilable | The quantity of material to override. |
| styleOverride | integer:nilable | The style index to override. |
| traitTypeOverride | [ItemTraitType|#ItemTraitType]:nilable | The item trait type to override. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| patternName | string | The name of the smithing pattern. |
| baseName | string | The base name of the smithing pattern. |
| icon | textureName | The texture name for the pattern icon. |
| numMaterials | integer | The number of materials required. |
| numTraitsRequired | integer | The number of traits required. |
| numTraitsKnown | integer | The number of traits known. |
| resultItemFilterType | [ItemFilterType|#ItemFilterType] | The item filter type of the resulting item. |

## Example

```lua
local _, _, icon = GetSmithingPatternInfo(patternIndex, materialIndex, materialQuantity, styleIndex, traitIndex)
