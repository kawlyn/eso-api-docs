+++
title = "GetAntiquityQuality"
api_version = "101051"
category = "General"
+++

# GetAntiquityQuality

Returns the quality level of the antiquity with the specified ID.

## Signature

```lua
GetAntiquityQuality(*integer* _antiquityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| antiquityId | integer | The ID of the antiquity. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| antiquityQuality | [AntiquityQuality|#AntiquityQuality] | The quality level of the antiquity. |

## Example

```lua
local antiquityId = 12345
local antiquityQuality = GetAntiquityQuality(antiquityId)
