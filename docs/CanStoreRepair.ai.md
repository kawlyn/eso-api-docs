+++
title = "CanStoreRepair"
api_version = "101051"
category = "General"
+++

# CanStoreRepair

Checks whether the player can store items for repair in the current store context.

## Signature

```lua
* CanStoreRepair()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canRepair | bool | Indicates whether the player can store items for repair. |

## Example

```lua
if CanStoreRepair() then
    self.modeBar:Add(SI_STORE_MODE_REPAIR, { REPAIR_FRAGMENT }, self.repairButtonData)
end
