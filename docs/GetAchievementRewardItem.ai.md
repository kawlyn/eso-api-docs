+++
title = "GetAchievementRewardItem"
api_version = "101051"
category = "General"
+++

# GetAchievementRewardItem

Retrieves information about the item reward associated with a specific achievement ID.

## Signature

```lua
GetAchievementRewardItem(achievementId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| achievementId | integer | The ID of the achievement. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasRewardOfType | bool | True if the achievement has an item reward. |
| itemName | string | The name of the item. |
| iconTextureName | string | The icon texture name of the item. |
| displayQuality | [ItemDisplayQuality|#ItemDisplayQuality] | The display quality of the item. |

## Example

```lua
local hasRewardItem, itemName, iconTextureName, displayQuality = GetAchievementRewardItem(achievementId)
if hasRewardItem then
    -- Handle item reward
end
