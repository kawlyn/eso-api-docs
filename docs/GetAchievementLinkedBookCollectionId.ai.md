+++
title = "GetAchievementLinkedBookCollectionId"
api_version = "101051"
category = "General"
+++

# GetAchievementLinkedBookCollectionId

Returns the ID of the book collection linked to the specified achievement.

## Signature

```lua
GetAchievementLinkedBookCollectionId(achievementId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| achievementId | integer | The ID of the achievement to look up. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| bookCollectionId | integer | The ID of the book collection linked to the achievement. |

## Example

```lua
local bookCollectionId = GetAchievementLinkedBookCollectionId(achievementId)
