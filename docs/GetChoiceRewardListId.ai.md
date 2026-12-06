+++
title = "GetChoiceRewardListId"
api_version = "101051"
category = "General"
+++

# GetChoiceRewardListId

Returns the ID of the reward list associated with a specific choice reward.

## Signature

```lua
GetChoiceRewardListId(*integer* _rewardId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardId | integer | The ID of the choice reward. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardListId | integer | The ID of the reward list for the choice reward. |

## Example

```lua
local rewardListId = GetChoiceRewardListId(rewardId)
