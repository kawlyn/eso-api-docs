+++
title = "DoesTelVarAmountPreventQueuing"
api_version = "101051"
category = "General"
+++

# DoesTelVarAmountPreventQueuing

Checks if the current Tel Var amount prevents the player from queuing for activities.

## Signature

```lua
DoesTelVarAmountPreventQueuing()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isPreventedFromQueuing | bool | Indicates whether the current Tel Var amount prevents the player from queuing. |

## Example

```lua
if DoesTelVarAmountPreventQueuing() then
    d("Cannot queue due to Tel Var amount.")
end
