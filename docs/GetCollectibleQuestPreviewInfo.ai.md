+++
title = "GetCollectibleQuestPreviewInfo"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectibleQuestPreviewInfo

Returns the quest name and background text for a collectible.

## Signature

```lua
GetCollectibleQuestPreviewInfo(*integer* _collectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| questName | string | The name of the quest associated with the collectible. |
| backgroundText | string | The background text associated with the collectible's quest. |

## Example

```lua
local questName, backgroundText = GetCollectibleQuestPreviewInfo(12345)
