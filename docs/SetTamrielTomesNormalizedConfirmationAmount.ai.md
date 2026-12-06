+++
title = "SetTamrielTomesNormalizedConfirmationAmount"
api_version = "101051"
category = "General"
+++

# SetTamrielTomesNormalizedConfirmationAmount

Sets the normalized confirmation amount for Tamriel Tomes to the specified value.

## Signature

```lua
SetTamrielTomesNormalizedConfirmationAmount(*number* _aNormalizedConfirmationAmount_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| aNormalizedConfirmationAmount | number | Sets the normalized confirmation amount to the specified value. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
if multiplier == 1 then
    SetTamrielTomesNormalizedConfirmationAmount(100)
else
    SetTamrielTomesNormalizedConfirmationAmount(0)
end
