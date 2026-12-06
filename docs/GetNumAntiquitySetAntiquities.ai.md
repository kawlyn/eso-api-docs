+++
title = "GetNumAntiquitySetAntiquities"
api_version = "101051"
category = "General"
+++

# GetNumAntiquitySetAntiquities

Returns the number of antiquities in the specified antiquity set.

## Signature

```lua
GetNumAntiquitySetAntiquities(*integer* _antiquitySetId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| antiquitySetId | integer | The ID of the antiquity set to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numAntiquities | integer | The number of antiquities in the set. |

## Example

```lua
local antiquityId = GetDigSpotAntiquityId()
local antiquitySetId = GetAntiquitySetId(antiquityId)
local numFadeAnimations = GetNumAntiquitySetAntiquities(antiquitySetId)
