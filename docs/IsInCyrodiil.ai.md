+++
title = "IsInCyrodiil"
api_version = "101051"
category = "General"
+++

# IsInCyrodiil

Checks if the player is currently in the Cyrodiil Alliance War zone.

## Signature

```lua
IsInCyrodiil()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isInCyrodiil | bool | Returns true if the player is in Cyrodiil, false otherwise. |

## Example

```lua
if IsInCyrodiil() then
    -- Logic for Cyrodiil
end
