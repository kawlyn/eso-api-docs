+++
title = "GetAntiquityLeadTimeRemainingSeconds"
api_version = "101051"
category = "General"
+++

# GetAntiquityLeadTimeRemainingSeconds

Returns the remaining lead time in seconds for a specific antiquity.

## Signature

```lua
GetAntiquityLeadTimeRemainingSeconds(*integer* _antiquityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| antiquityId | integer | The ID of the antiquity. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| leadTimeRemainingSeconds | integer | The remaining lead time in seconds. |

## Example

```lua
local timeRemaining = GetAntiquityLeadTimeRemainingSeconds(antiquityId)
