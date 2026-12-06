+++
title = "GetAntiquitySetQuality"
api_version = "101051"
category = "General"
+++

# GetAntiquitySetQuality

Returns the quality level of the specified antiquity set.

## Signature

```lua
GetAntiquitySetQuality(*integer* _antiquitySetId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| antiquitySetId | integer | The ID of the antiquity set. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| antiquityQuality | [AntiquityQuality|#AntiquityQuality] | The quality level of the antiquity set. |

## Example

```lua
local quality = GetAntiquitySetQuality(antiquitySetId)
