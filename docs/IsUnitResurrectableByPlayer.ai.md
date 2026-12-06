+++
title = "IsUnitResurrectableByPlayer"
api_version = "101051"
category = "General"
+++

# IsUnitResurrectableByPlayer

Checks whether a specific unit can be resurrected by the player.

## Signature

```lua
IsUnitResurrectableByPlayer(*string* _unitTag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isResurrectable | bool | True if the unit can be resurrected by the player, otherwise false. |

## Example

```lua
if IsUnitResurrectableByPlayer(unitTag) then
    -- Logic to show resurrect label
end
