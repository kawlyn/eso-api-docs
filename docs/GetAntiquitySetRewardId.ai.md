+++
title = "GetAntiquitySetRewardId"
api_version = "101051"
category = "General"
+++

# GetAntiquitySetRewardId

Returns the ID of the reward associated with the specified antiquity set.

## Signature

```lua
GetAntiquitySetRewardId(integer antiquitySetId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| antiquitySetId | integer | The ID of the antiquity set. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardId | integer | The ID of the reward associated with the antiquity set. |

## Example

```lua
local rewardId = GetAntiquitySetRewardId(antiquitySetId)
