+++
title = "GetTributeMechanicTargetingText"
api_version = "101051"
category = "General"
+++

# GetTributeMechanicTargetingText

Returns the targeting text string for a specific Tribute mechanic based on the provided parameters.

## Signature

```lua
GetTributeMechanicTargetingText(*[TributeMechanic|#TributeMechanic]* _mechanicType_, *integer* _quantity_, *integer* _param1_, *integer* _param2_, *integer* _param3_, *string* _targetingFormatterOverrideText_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| mechanicType | [TributeMechanic|#TributeMechanic] | The type of Tribute mechanic. |
| quantity | integer | The quantity of the mechanic. |
| param1 | integer | An additional parameter for the mechanic. |
| param2 | integer | An additional parameter for the mechanic. |
| param3 | integer | An additional parameter for the mechanic. |
| targetingFormatterOverrideText | string | The override text for the targeting formatter. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| targetingText | string | The resulting targeting text string. |

## Example

```lua
local mechanicType, quantity, param1, param2, param3, targetingFormatterOverrideText = GetTributeTargetSelectionMechanicInfo()
local instructionText = GetTributeMechanicTargetingText(mechanicType, quantity, param1, param2, param3, targetingFormatterOverrideText)
