+++
title = "GetAntiquitySetIcon"
api_version = "101051"
category = "General"
+++

# GetAntiquitySetIcon

Retrieves the icon texture file for a specific antiquity set.

## Signature

```lua
GetAntiquitySetIcon(integer antiquitySetId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| antiquitySetId | integer | The ID of the antiquity set. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| iconFileIndex | textureName | The icon texture file for the antiquity set. |

## Example

```lua
local icon = GetAntiquitySetIcon(antiquitySetId)
