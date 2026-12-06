+++
title = "GetAntiquityName"
api_version = "101051"
category = "General"
+++

# GetAntiquityName

Returns the name of the antiquity associated with the provided ID.

## Signature

```lua
GetAntiquityName(*integer* _antiquityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| antiquityId | integer | The unique identifier of the antiquity. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the antiquity. |

## Example

```lua
local antiquityId = 12345
local antiquityName = GetAntiquityName(antiquityId)
print(antiquityName)
