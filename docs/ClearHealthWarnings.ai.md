+++
title = "ClearHealthWarnings"
api_version = "101051"
category = "General"
+++

# ClearHealthWarnings

Clears all health warnings displayed to the player.

## Signature

```lua
ClearHealthWarnings()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
-- Clear health warnings when the player dies
local function PlayerDead()
    ClearHealthWarnings()
end
