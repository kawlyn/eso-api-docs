+++
title = "IsItemAffectedByPairedPoison"
api_version = "101051"
category = "General"
+++

# IsItemAffectedByPairedPoison

Checks if the item in the specified equipment slot is affected by a paired poison.

## Signature

```lua
IsItemAffectedByPairedPoison(equipSlot)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| equipSlot | EquipSlot | The equipment slot to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasPairedPoison | bool | True if the item is affected by a paired poison. |

## Example

```lua
if IsItemAffectedByPairedPoison(equipSlot) then
    -- Display tooltip message about suppressed enchant
end
