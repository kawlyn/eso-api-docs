+++
title = "CanRerollCurrentBuffSelectorOptions"
api_version = "101051"
category = "General"
+++

# CanRerollCurrentBuffSelectorOptions

Checks if the player can reroll the current buff selector options.

## Signature

```lua
CanRerollCurrentBuffSelectorOptions()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canRerollBuffs | bool | True if the player can reroll the current buff selector options, false otherwise. |

## Example

```lua
local canRerollBuffs = CanRerollCurrentBuffSelectorOptions()
if canRerollBuffs then
    -- Logic to enable reroll functionality
end
