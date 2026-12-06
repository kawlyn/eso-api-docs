+++
title = "GetAntiquityRewardId"
api_version = "101051"
category = "General"
+++

# GetAntiquityRewardId

Retrieves the reward ID associated with a specific antiquity.

## Signature

```lua
GetAntiquityRewardId(integer antiquityId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| antiquityId | integer | The ID of the antiquity to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardId | integer | The reward ID for the antiquity. |

## Example

```lua
local rewardId = GetAntiquityRewardId(antiquityId)
