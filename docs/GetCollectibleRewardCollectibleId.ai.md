+++
title = "GetCollectibleRewardCollectibleId"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectibleRewardCollectibleId

Returns the collectible ID associated with a given reward entry ID.

## Signature

```lua
GetCollectibleRewardCollectibleId(*integer* _rewardId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardId | integer | The ID of the reward entry. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible represented by the reward entry. |

## Example

```lua
local collectibleId = GetCollectibleRewardCollectibleId(rewardId)
