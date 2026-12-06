+++
title = "GetCollectibleAssociatedQuestState"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectibleAssociatedQuestState

Returns the quest state associated with a specific collectible.

## Signature

```lua
GetCollectibleAssociatedQuestState(*integer* _collectibleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| questState | [CollectibleAssociatedQuestState] | The quest state associated with the collectible. |

## Example

```lua
local questState = GetCollectibleAssociatedQuestState(collectibleId)
