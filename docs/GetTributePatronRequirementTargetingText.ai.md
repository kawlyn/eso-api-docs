+++
title = "GetTributePatronRequirementTargetingText"
api_version = "101051"
category = "General"
+++

# GetTributePatronRequirementTargetingText

Returns the targeting text for a patron requirement based on the provided parameters.

## Signature

```lua
GetTributePatronRequirementTargetingText(*[TributePatronRequirement|#TributePatronRequirement]* _requirementType_, *integer* _quantity_, *integer* _param1_, *integer* _param2_, *string* _targetingFormatterOverrideText_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| requirementType | [TributePatronRequirement|#TributePatronRequirement] | The type of patron requirement. |
| quantity | integer | The quantity of the requirement. |
| param1 | integer | First integer parameter. |
| param2 | integer | Second integer parameter. |
| targetingFormatterOverrideText | string | Optional text to override the default formatting. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| targetingText | string | The targeting text string. |

## Example

```lua
local requirementType, quantity, param1, param2, targetingFormatterOverrideText = GetTributeTargetSelectionRequirementInfo()
instructionText = GetTributePatronRequirementTargetingText(requirementType, quantity, param1, param2, targetingFormatterOverrideText)
