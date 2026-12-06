+++
title = "GetCrownCrateRewardCrateId"
api_version = "101051"
category = "General"
+++

# GetCrownCrateRewardCrateId

Returns the ID of the Crown Crate associated with a specific reward entry.

## Signature

```lua
GetCrownCrateRewardCrateId(*integer* _rewardId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardId | integer | The ID of the reward entry. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| crateId | integer | The ID of the Crown Crate associated with the reward entry. |

## Example

```lua
local rewardId = 12345
local crateId = GetCrownCrateRewardCrateId(rewardId)
