+++
title = "DoesAntiquityNeedCombination"
api_version = "101051"
category = "General"
+++

# DoesAntiquityNeedCombination

Checks if a specific antiquity requires combination.

## Signature

```lua
DoesAntiquityNeedCombination(*integer* antiquityId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| antiquityId | integer | The ID of the antiquity to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| needsCombination | bool | True if the antiquity requires combination, false otherwise. |

## Example

```lua
local needsCombination = DoesAntiquityNeedCombination(antiquityId)
if needsCombination then
    -- Logic to handle the antiquity requiring combination
end
