+++
title = "CanScryForAntiquity"
api_version = "101051"
category = "General"
+++

# CanScryForAntiquity

Checks if the player can scry for a specific antiquity based on skill requirements.

## Signature

```lua
CanScryForAntiquity(integer antiquityId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| antiquityId | integer | The ID of the antiquity to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| scryingResult | AntiquityScryingResult | A result indicating whether the player can scry the antiquity. |

## Example

```lua
local scryResult = CanScryForAntiquity(self:GetId())
if scryResult == ANTIQUITY_SCRYING_RESULT_SUCCESS then
    return true
else
    return false, GetString("SI_ANTIQUITYSCRYINGRESULT", scryResult)
end
