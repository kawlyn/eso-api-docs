+++
title = "IsGameCameraUnitHighlightedAttackable"
api_version = "101051"
category = "General"
+++

# IsGameCameraUnitHighlightedAttackable

Checks whether the unit currently highlighted by the game camera is attackable.

## Signature

```lua
IsGameCameraUnitHighlightedAttackable()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| attackable | bool | Indicates whether the unit currently highlighted by the game camera is attackable. |

## Example

```lua
if IsGameCameraUnitHighlightedAttackable() then
    -- Logic to handle attackable unit
end
