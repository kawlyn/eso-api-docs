+++
title = "HasEsoPlusFreeTrialNotification"
api_version = "101051"
category = "General"
+++

# HasEsoPlusFreeTrialNotification

Checks whether the player has a free trial notification pending.

## Signature

```lua
HasEsoPlusFreeTrialNotification()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasFreeTrialNotification | bool | Checks whether the player has a free trial notification pending. |

## Example

```lua
if HasEsoPlusFreeTrialNotification() then
    self:AddNotification()
end
