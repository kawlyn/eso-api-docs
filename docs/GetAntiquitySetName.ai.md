+++
title = "GetAntiquitySetName"
api_version = "101051"
category = "General"
+++

# GetAntiquitySetName

Returns the name of the antiquity set associated with the provided ID.

## Signature

```lua
GetAntiquitySetName(*integer* _antiquitySetId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| antiquitySetId | integer | The ID of the antiquity set. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the antiquity set. |

## Example

```lua
local antiquitySetId = 12345
local antiquitySetName = GetAntiquitySetName(antiquitySetId)
print(antiquitySetName)
