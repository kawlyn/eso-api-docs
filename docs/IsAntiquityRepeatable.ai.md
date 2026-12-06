+++
title = "IsAntiquityRepeatable"
api_version = "101051"
category = "General"
+++

# IsAntiquityRepeatable

Checks whether an antiquity can be repeated.

## Signature

```lua
IsAntiquityRepeatable(integer antiquityId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| antiquityId | integer | The ID of the antiquity. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| allowsRepeats | bool | True if the antiquity can be repeated, false otherwise. |

## Example

```lua
local isRepeatable = IsAntiquityRepeatable(antiquityId)
