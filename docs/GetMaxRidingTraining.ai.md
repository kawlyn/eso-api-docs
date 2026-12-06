+++
title = "GetMaxRidingTraining"
api_version = "101051"
category = "General"
+++

# GetMaxRidingTraining

Returns the maximum training level for a specified riding skill type.

## Signature

```lua
GetMaxRidingTrain(*[RidingTrainType|#RidingTrainType]* _trainTypeIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| trainTypeIndex | [RidingTrainType|#RidingTrainType] | The type of riding skill to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| maxValue | integer | The maximum training level for the specified riding skill type. |

## Example

```lua
local maxLevel = GetMaxRidingTraining(RidingTrainType.Mount)
