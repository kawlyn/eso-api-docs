+++
title = "MeetsAntiquityRequirementsForScrying"
api_version = "101051"
category = "General"
+++

# MeetsAntiquityRequirementsForScrying

Checks if the specified antiquity meets the requirements to be scried in the specified zone.

## Signature

```lua
MeetsAntiquityRequirementsForScrying(integer antiquityId, integer:nilable zoneId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| antiquityId | integer | The ID of the antiquity to check. |
| zoneId | integer:nilable | The ID of the zone to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| scryingResult | [AntiquityScryingResult|#AntiquityScryingResult] | The result of the scrying requirements check. |

## Example

```lua
local scryingResult = MeetsAntiquityRequirementsForScrying(antiquityId, zoneId)
if scryingResult == ANTIQUITY_SCRYING_RESULT_SUCCESS then
    -- Logic to proceed
end
