+++
title = "DoesAntiquityPassVisibilityRequirements"
api_version = "101051"
category = "General"
+++

# DoesAntiquityPassVisibilityRequirements

Checks if an antiquity meets visibility requirements and returns a boolean indicating visibility along with an error string ID.

## Signature

```lua
DoesAntiquityPassVisibilityRequirements(antiquityId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| antiquityId | integer | The ID of the antiquity to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isVisible | bool | True if the antiquity is visible, false otherwise. |
| errorStringId | integer | The ID of the error string explaining why the antiquity might not be visible. |

## Example

```lua
local isVisible, errorStringId = DoesAntiquityPassVisibilityRequirements(12345)
