+++
title = "AddTrainingToAllocationRequest"
api_version = "101051"
category = "General"
+++

# AddTrainingToAllocationRequest

Adds skill lines to the training allocation request.

## Signature

```lua
AddTrainingToAllocationRequest(*integer* _skillLineIdsToTrain_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillLineIdsToTrain | integer | A table of skill line IDs to add to the training allocation request. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local pendingLines = {123, 456, 789}
AddTrainingToAllocationRequest(unpack(pendingLines))
