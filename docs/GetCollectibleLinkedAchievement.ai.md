+++
title = "GetCollectibleLinkedAchievement"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectibleLinkedAchievement

Returns the achievement ID associated with the specified collectible ID.

## Signature

```lua
GetCollectibleLinkedAchievement(*integer* _collectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| achievementId | integer | The achievement ID linked to the collectible. |

## Example

```lua
local achievementId = GetCollectibleLinkedAchievement(12345)
