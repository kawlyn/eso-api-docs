+++
title = "SetAntiquitySetFragment"
api_version = "101051"
category = "General"
+++

# SetAntiquitySetFragment

Sets the fragment data for the antiquity tooltip based on the provided antiquity ID.

## Signature

```lua
SetAntiquitySetFragment(integer antiquityId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| antiquityId | integer | The ID of the antiquity to display the fragment for in the tooltip. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
AntiquityTooltip:SetAntiquitySetFragment(antiquityData:GetId())
