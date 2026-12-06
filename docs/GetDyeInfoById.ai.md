+++
title = "GetDyeInfoById"
api_version = "101051"
category = "General"
+++

# GetDyeInfoById

Retrieves information about a dye item, including its name, color components, rarity, and known status.

## Signature

```lua
GetDyeInfoById(*integer* _dyeId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| dyeId | integer | The ID of the dye item. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| dyeName | string | The name of the dye. |
| known | bool | Whether the player knows this dye. |
| rarity | [DyeRarity|#DyeRarity] | The rarity tier of the dye. |
| hueCategory | [DyeHueCategory|#DyeHueCategory] | The category of the dye hue. |
| achievementId | integer | The achievement ID associated with the dye. |
| r | number | The red color component. |
| g | number | The green color component. |
| b | number | The blue color component. |
| sortKey | integer | The sort key for the dye. |

## Example

```lua
local dyeName, known, rarity, hueCategory, achievementId, r, g, b, sortKey = GetDyeInfoById(12345)
