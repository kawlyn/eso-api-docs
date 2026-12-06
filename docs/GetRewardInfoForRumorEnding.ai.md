+++
title = "GetRewardInfoForRumorEnding"
api_version = "101051"
category = "General"
+++

# GetRewardInfoForRumorEnding

Retrieves the reward ID and quantity for a specific rumor ending ID.

## Signature

```lua
GetRewardInfoForRumorEnding(*integer* _rumorEndingId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rumorEndingId | integer | The ID of the rumor ending. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardId | integer | The ID of the reward. |
| quantity | integer | The quantity of the reward. |

## Example

```lua
local rewardId, quantity = GetRewardInfoForRumorEnding(rumorEnding)
