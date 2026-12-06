+++
title = "TrainRiding"
api_version = "101051"
category = "General"
+++

# TrainRiding

Trains the player's riding skill based on the specified type index.

## Signature

```lua
TrainRiding(*[RidingTrainType|#RidingTrainType]* _trainTypeIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| trainTypeIndex | #RidingTrainType | The type of riding skill to train. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
TrainRiding(control.trainingType)
