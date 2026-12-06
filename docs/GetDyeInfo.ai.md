+++
title = "GetDyeInfo"
api_version = "101051"
category = "General"
+++

# GetDyeInfo

Retrieves detailed information about a specific dye by its index.

## Signature

```lua
GetDyeInfo(*luaindex* _dyeIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| dyeIndex | luaindex | The index of the dye to retrieve information for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| dyeName | string | The name of the dye. |
| known | bool | Whether the player knows this dye. |
| rarity | [DyeRarity|#DyeRarity] | The rarity tier of the dye. |
| hueCategory | [DyeHueCategory|#DyeHueCategory] | The hue category of the dye. |
| achievementId | integer | The achievement ID associated with the dye. |
| r | number | The red channel value. |
| g | number | The green channel value. |
| b | number | The blue channel value. |
| sortKey | integer | A value used for sorting. |
| dyeId | integer | The unique ID of the dye. |

## Example

```lua
for dyeIndex = 1, GetNumDyes() do
    local dyeName, known, rarity, hueCategory, achievementId, r, g, b, sortKey, dyeId = GetDyeInfo(dyeIndex)
end
