+++
title = "GetAntiquitySetId"
api_version = "101051"
category = "General"
+++

# GetAntiquitySetId

Returns the ID of the antiquity set for a given antiquity ID.

## Signature

```lua
GetAntiquitySetId(integer antiquityId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| antiquityId | integer | The ID of the antiquity. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| setId | integer | The ID of the antiquity set. |

## Example

```lua
local antiquityId = 12345
local antiquitySetId = GetAntiquitySetId(antiquityId)
